"""Recheck hand-labelled scanlines in the frozen screenshots, in image pixels."""
from pathlib import Path
from itertools import groupby
from struct import unpack_from
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
# y inside a gap between items, y inside the following break, then two y
# positions crossing filled panels. See content/komposisjon.md for the labels.
SAMPLES = {
    "digdir-desktop": (1440, 4940, 1440, 1750, 1230, 1880),
    "digdir-mobile": (390, 10285, 1690, 3240, 1410, 3400),
    "mattilsynet-desktop": (1440, 2336, 795, 980, 720, 1120),
    "mattilsynet-mobile": (390, 3507, 645, 1220, 582, 1530),
    "arbeidstilsynet-desktop": (1440, 4104, 565, 900, 965, 1800),
    "arbeidstilsynet-mobile": (390, 4775, 300, 820, None, None),
    "finn-mobile": (390, 3975, 405, 510, None, None),
}


def rows(path, width, height):
    if not shutil.which("sips"):
        from PIL import Image
        with Image.open(path) as source:
            if source.size != (width, height):
                raise ValueError(f"Check dimensions of {path}")
            rgb = source.convert("RGB")
            return [rgb.crop((0, y, width, y+1)).tobytes() for y in range(height)]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp, "shot.bmp")
        subprocess.run(["sips", "-s", "format", "bmp", str(path), "--out", str(out)],
                       stdout=subprocess.DEVNULL, check=True)
        data = out.read_bytes()
    offset, w, h, _, bits = unpack_from("<IxxxxiiHH", data, 10)
    if (w, abs(h), bits) != (width, height, 24):
        raise ValueError(f"Check dimensions or BMP format of {path}")
    stride = (3*w+3)//4*4
    lines = [data[i:i+3*w] for i in range(offset, offset+height*stride, stride)]
    return lines if h < 0 else lines[::-1]


def band(lines, y):
    # Every row must be uniform. A background colour may change across rows.
    def uniform(line):
        return line == line[:3] * (len(line)//3)
    if not uniform(lines[y]):
        raise ValueError(f"Recheck annotation at y={y}")
    a, b = y, y+1
    while a and uniform(lines[a-1]):
        a -= 1
    while b < len(lines) and uniform(lines[b]):
        b += 1
    return a, b


def edges(line):
    # Ignore isolated lettering and icons. This only works for filled panels.
    pixels = range(0, len(line), 3)
    runs = groupby(pixels, lambda x: line[x:x+3] != line[:3])
    return [xs[0]//3 for filled, run in runs if filled and len(xs := list(run)) >= 35]


if __name__ == "__main__":
    for slug, (width, height, a, b, x, z) in SAMPLES.items():
        lines = rows(ROOT / "static/screenshots" / (slug+".png"), width, height)
        inner, outer = band(lines, a), band(lines, b)
        gap = inner[1]-inner[0]
        transition = outer[1]-outer[0]
        axes = (edges(lines[x]), edges(lines[z])) if x is not None else None
        print(slug, inner, outer, gap, transition, round(transition/gap, 2), axes)
