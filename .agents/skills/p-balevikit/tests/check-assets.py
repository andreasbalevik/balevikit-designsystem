"""Smoke-test p-balevikit assets.py sizing, hero ranking and logo colours."""

import importlib.util
import json
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ASSETS = REPO / "scripts/assets.py"

spec = importlib.util.spec_from_file_location("assets", ASSETS)
assets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assets)

failures = []


def expect(condition, label):
    print(("PASS " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def craft_png(width, height, color=(0, 0, 0)):
    raw = b"".join(b"\x00" + bytes(color) * width for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")


def craft_logo():
    width = height = 32
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        for _x in range(width):
            if y < 16:
                raw.extend((0x2B, 0x54, 0x3A))
            elif y < 24:
                raw.extend((0x8C, 0x6D, 0x46))
            else:
                raw.extend((255, 255, 255))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")


def craft_jpeg(width, height):
    sof = bytes([
        0xFF, 0xC0, 0x00, 0x0B, 0x08,
        (height >> 8) & 255, height & 255,
        (width >> 8) & 255, width & 255,
        0x01, 0x01, 0x11, 0x00,
    ])
    return b"\xff\xd8" + sof + b"\xff\xd9"


def craft_gif(width, height):
    return b"GIF89a" + struct.pack("<HH", width, height)


def craft_webp(width, height):
    payload = bytes(4) + (width - 1).to_bytes(3, "little") + (height - 1).to_bytes(3, "little")
    chunk_bytes = b"VP8X" + struct.pack("<I", len(payload)) + payload
    body = b"WEBP" + chunk_bytes
    return b"RIFF" + struct.pack("<I", len(body)) + body


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    images = root / "images"
    images.mkdir()
    files = {
        "wide.png": craft_png(1600, 900),
        "panorama.png": craft_png(3000, 800),
        "portrait.png": craft_png(900, 1400),
        "small.png": craft_png(640, 480),
        "square.png": craft_png(1000, 1000),
        "photo.jpg": craft_jpeg(1920, 1080),
        "mark.gif": craft_gif(32, 32),
        "banner.webp": craft_webp(1200, 800),
        "notes.txt": b"not an image",
    }
    for name, data in files.items():
        (images / name).write_bytes(data)
    logo = root / "logo.png"
    logo.write_bytes(craft_logo())

    expect(assets.jpeg_size(files["photo.jpg"]) == (1920, 1080), "jpeg header size")
    expect(assets.gif_size(files["mark.gif"]) == (32, 32), "gif header size")
    expect(assets.webp_size(files["banner.webp"]) == (1200, 800), "webp header size")
    expect(assets.read_size(images / "wide.png", pillow=False) == (1600, 900), "png size without Pillow")

    report = assets.audit(images, logo, pillow=False)
    by_name = {item["file"]: item for item in report["images"]}
    expect(report["count"] == 8, "non-images are skipped")
    expect(by_name["wide.png"]["orientation"] == "landscape" and by_name["wide.png"]["low_res"] is False, "wide landscape")
    expect(by_name["wide.png"]["aspect_ratio"] == 1.778, "aspect ratio rounded to 3 decimals")
    expect(by_name["portrait.png"]["orientation"] == "portrait", "portrait")
    expect(by_name["square.png"]["orientation"] == "square", "square")
    expect(by_name["small.png"]["low_res"] is True, "width under 800 is low-res")
    expect(by_name["photo.jpg"]["width"] == 1920 and by_name["banner.webp"]["width"] == 1200, "jpeg and webp headers")
    expect(report["hero_candidates"][0] == "photo.jpg", "best hero is the largest in-range landscape")
    expect(report["hero_candidates"].index("wide.png") < report["hero_candidates"].index("panorama.png"),
           "a standard landscape ranks above an extreme panorama")
    expect("portrait.png" not in report["hero_candidates"] and "small.png" not in report["hero_candidates"], "portrait and low-res are not heroes")
    expect("square.png" not in report["hero_candidates"], "square is not a hero")
    expect(report["logo"]["colors"] == [] and "Pillow" in report["logo"]["note"], "missing Pillow skips logo colours")

    colors = assets.dominant_colors([(0x2B, 0x54, 0x3A)] * 20 + [(0x8C, 0x6D, 0x46)] * 5 + [(250, 250, 250)] * 30)
    expect(colors[0] == "#2B543A" and "#8C6D46" in colors and all(color not in colors for color in ("#FAFAFA", "#FFFFFF")), "neutrals dropped, brand colours kept")

    if assets.load_pillow() is not None:
        coloured = assets.audit(images, logo)
        expect(coloured["pillow"] is True, "Pillow path reports itself")
        expect(coloured["logo"]["colors"][0] == "#2B543A", "logo green is the dominant colour")
        expect("#8C6D46" in coloured["logo"]["colors"], "logo ochre is kept")
        expect(all(color.upper() not in {"#FFFFFF", "#FAFAFA"} for color in coloured["logo"]["colors"]), "logo white is ignored")
    else:
        print("SKIP Pillow colour round-trip (Pillow is not installed)")

    proc = subprocess.run([sys.executable, str(ASSETS), str(images), "--logo", str(logo)], capture_output=True, text=True)
    expect(proc.returncode == 0, "assets.py fixture exits 0")
    payload = json.loads(proc.stdout)
    expect(payload["summary"].startswith("8 images"), "CLI summary counts the fixture")
    expect(payload["hero_candidates"][0] == "photo.jpg", "CLI hero candidate matches")

    missing = subprocess.run([sys.executable, str(ASSETS), str(root / "absent")], capture_output=True, text=True)
    expect(missing.returncode != 0 and "not found" in missing.stderr + missing.stdout, "missing directory is a clear error")

if failures:
    print(f"{len(failures)} check(s) failed")
    sys.exit(1)
print("All asset checks passed")
