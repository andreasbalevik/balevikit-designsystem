"""Audit downloaded images for size, orientation, hero crops and logo colour.

Uses Pillow when it is installed. Without Pillow, dimensions still come from
file headers and logo colours are reported as unavailable.
"""
import argparse
import json
import struct
from pathlib import Path

EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg"}
HEADER_BYTES = 1024 * 1024


def load_pillow():
    try:
        from PIL import Image
    except ImportError:
        return None
    return Image


def png_size(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def gif_size(data):
    if len(data) < 10 or data[:6] not in (b"GIF87a", b"GIF89a"):
        return None
    return struct.unpack("<HH", data[6:10])


def jpeg_size(data):
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    i = 2
    while i + 1 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xD9, 0xDA):
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:
            continue
        if i + 2 > len(data):
            break
        length = struct.unpack(">H", data[i:i + 2])[0]
        if marker in sof and i + 7 <= len(data):
            height, width = struct.unpack(">HH", data[i + 3:i + 7])
            return width, height
        i += length
    return None


def webp_size(data):
    if len(data) < 30 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None
    chunk = data[12:16]
    if chunk == b"VP8X":
        width = 1 + int.from_bytes(data[24:27], "little")
        height = 1 + int.from_bytes(data[27:30], "little")
        return width, height
    if chunk == b"VP8L" and data[20] == 0x2F:
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8 ":
        start = data.find(b"\x9d\x01\x2a", 20, 64)
        if start != -1 and start + 7 <= len(data):
            width = int.from_bytes(data[start + 3:start + 5], "little") & 0x3FFF
            height = int.from_bytes(data[start + 5:start + 7], "little") & 0x3FFF
            return width, height
    return None


def svg_size(data):
    text = data.decode("utf-8", errors="replace")
    import re
    box = re.search(
        r'viewBox\s*=\s*["\']\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)',
        text,
    )
    if box:
        return int(float(box.group(1))), int(float(box.group(2)))
    sized = re.search(
        r'<svg\b[^>]*\bwidth\s*=\s*["\']([\d.]+)[^"\']*["\'][^>]*\bheight\s*=\s*["\']([\d.]+)',
        text,
    )
    if sized:
        return int(float(sized.group(1))), int(float(sized.group(2)))
    return None


def header_size(path):
    suffix = path.suffix.lower()
    data = path.read_bytes()[:HEADER_BYTES]
    if suffix == ".png":
        return png_size(data)
    if suffix == ".gif":
        return gif_size(data)
    if suffix in {".jpg", ".jpeg"}:
        return jpeg_size(data)
    if suffix == ".webp":
        return webp_size(data)
    if suffix == ".svg":
        return svg_size(path.read_bytes()[:HEADER_BYTES])
    return None


def pillow_size(path, image_cls):
    with image_cls.open(path) as image:
        width, height = image.size
        exif = image.getexif() if hasattr(image, "getexif") else None
        orientation = exif.get(274) if exif else None
        if orientation in (5, 6, 7, 8):
            width, height = height, width
        if width and height:
            return width, height
    return None


def read_size(path, pillow=None):
    if pillow is not False:
        image_cls = load_pillow() if pillow is None else pillow
        if image_cls is not None and path.suffix.lower() != ".svg":
            try:
                return pillow_size(path, image_cls)
            except Exception:
                pass
    try:
        return header_size(path)
    except OSError:
        return None


def classify(width, height):
    if not width or not height:
        return None, None, None
    ratio = round(width / height, 3)
    if 0.98 <= ratio <= 1.02:
        orientation = "square"
    elif width > height:
        orientation = "landscape"
    else:
        orientation = "portrait"
    return orientation, ratio, width < 800


def is_neutral(red, green, blue):
    peak = max(red, green, blue) / 255
    floor = min(red, green, blue) / 255
    if peak == 0:
        return True
    saturation = (peak - floor) / peak
    if saturation < 0.12:
        return True
    if peak >= 0.94 and saturation < 0.18:
        return True
    return False


def dominant_colors(pixels, limit=4):
    buckets = {}
    for red, green, blue in pixels:
        if is_neutral(red, green, blue):
            continue
        key = (red // 16, green // 16, blue // 16)
        total_r, total_g, total_b, count = buckets.get(key, (0, 0, 0, 0))
        buckets[key] = (total_r + red, total_g + green, total_b + blue, count + 1)
    ranked = sorted(buckets, key=lambda key: (-buckets[key][3], key))
    colors = []
    for key in ranked:
        total_r, total_g, total_b, count = buckets[key]
        color = "#{:02X}{:02X}{:02X}".format(total_r // count, total_g // count, total_b // count)
        if color not in colors:
            colors.append(color)
        if len(colors) >= limit:
            break
    return colors


def logo_report(path, pillow):
    image_cls = load_pillow() if pillow is None else pillow
    if not image_cls:
        return {"file": str(path), "colors": [], "note": "Pillow is not installed; logo colours were not extracted."}
    try:
        with image_cls.open(path) as image:
            image = image.convert("RGBA")
            image.thumbnail((48, 48))
            pixels = [(r, g, b) for r, g, b, a in image.getdata() if a >= 200]
    except Exception as error:
        return {"file": path.name, "colors": [], "note": "Logo could not be read: " + str(error)}
    colors = dominant_colors(pixels)
    report = {"file": str(path), "colors": colors}
    if not colors:
        report["note"] = "No distinct logo colour outside white and grey."
    return report


def hero_score(item):
    if item["orientation"] != "landscape" or item["low_res"] or not item["width"]:
        return None
    ratio = item["aspect_ratio"]
    fit = 1.0 if 1.25 <= ratio <= 2.5 else 0.45
    return fit * item["width"]


def iter_images(directory):
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        if any(part.startswith(".") for part in path.relative_to(directory).parts):
            continue
        yield path


def audit(directory, logo=None, pillow=None):
    images = []
    for path in iter_images(directory):
        size = read_size(path, pillow=pillow)
        width, height = size if size else (None, None)
        orientation, ratio, low_res = classify(width, height)
        item = {
            "file": path.relative_to(directory).as_posix(),
            "width": width,
            "height": height,
            "orientation": orientation,
            "aspect_ratio": ratio,
            "low_res": low_res,
        }
        if size is None:
            item["note"] = "unreadable"
        images.append(item)
    ranked = sorted(
        ((hero_score(item), item["file"]) for item in images if hero_score(item) is not None),
        key=lambda pair: (-pair[0], pair[1]),
    )
    heroes = [name for _, name in ranked[:5]]
    low_res = [item["file"] for item in images if item["low_res"]]
    pillow_used = load_pillow() is not None if pillow is None else bool(pillow)
    image_label = "image" if len(images) == 1 else "images"
    hero_label = "hero candidate" if len(heroes) == 1 else "hero candidates"
    report = {
        "directory": str(directory),
        "summary": f"{len(images)} {image_label}, {len(heroes)} {hero_label}, {len(low_res)} low-res",
        "pillow": pillow_used,
        "count": len(images),
        "low_res": low_res,
        "hero_candidates": heroes,
        "images": images,
    }
    if logo is not None:
        report["logo"] = logo_report(logo, None if pillow is None else pillow)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description="Audit downloaded images for a Balevikit draft.")
    parser.add_argument("directory", type=Path)
    parser.add_argument("--logo", type=Path)
    parser.add_argument("--summary", action="store_true", help="Print one line instead of JSON")
    args = parser.parse_args(argv)
    if not args.directory.is_dir():
        raise SystemExit(f"Image directory not found: {args.directory}")
    if args.logo is not None and not args.logo.is_file():
        raise SystemExit(f"Logo not found: {args.logo}")
    report = audit(args.directory, args.logo)
    if args.summary:
        print(report["summary"])
    else:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
