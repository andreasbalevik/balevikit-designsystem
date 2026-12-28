#!/usr/bin/env python3
"""Print a small, traceable inventory of local choice-layout evidence.

The case list is deliberately curated. This compiles cited observation lines and
checks capture presence/dimensions; it does not classify images or claim corpus
prevalence.
"""
from pathlib import Path
import argparse
import struct

CASES = [
    {
        "choice": "Kjente tjenestevalg som kompakte rader",
        "slug": "arbeidstilsynet",
        "sections": [("Komposisjon", ("illustrerte valg", "rader med pil"))],
        "captures": ("arbeidstilsynet-desktop.png", "arbeidstilsynet-mobile.png"),
    },
    {
        "choice": "Kategoriserte lenker med rader innenfor hver gruppe",
        "slug": "fremtind",
        "sections": [
            ("Undersider (fra manifest)", ("Forsikringene dine",)),
            ("Relasjoner", ("listelenker",)),
        ],
        "captures": (
            "fremtind--forsikringene-dine-desktop.png",
            "fremtind--forsikringene-dine-mobile.png",
        ),
    },
    {
        "choice": "Redaksjonelle saker som bildekort; tidfestede arrangementer som rader",
        "slug": "digdir",
        "sections": [
            ("Primitiver", ("news-grid", "events-list")),
            ("Komposisjon", ("datoene samles", "kortene blir én kolonne")),
        ],
        "captures": ("digdir-desktop.png", "digdir-mobile.png"),
    },
    {
        "choice": "Reiser der bilde gir kontekst, men fakta bærer sammenligningen",
        "slug": "havila-voyages",
        "sections": [
            ("Primitiver", ("current-offers", "recommended-trips")),
            ("Relasjoner", ("Kortene har hvert sitt bilde",)),
        ],
        "captures": ("havila-voyages-desktop.png", "havila-voyages-mobile.png"),
    },
]


def section_lines(path: Path, title: str):
    lines = path.read_text(encoding="utf-8").splitlines()
    active = False
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            heading = line[3:].strip().casefold()
            wanted = title.casefold()
            active = heading == wanted or heading.startswith(wanted + " ·")
            continue
        if active and line.strip():
            yield number, line.strip()


def png_size(path: Path):
    try:
        with path.open("rb") as f:
            header = f.read(24)
        if header[:8] != b"\x89PNG\r\n\x1a\n":
            return "ukjent format"
        width, height = struct.unpack(">II", header[16:24])
        return f"{width}×{height}"
    except OSError:
        return "mangler"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="research repository root (defaults to parent of scripts/)")
    root = parser.parse_args().root.resolve()
    for case in CASES:
        source = root / "content" / "patterns" / f"{case['slug']}.md"
        print(f"\n## {case['choice']} — {case['slug']}")
        for title, terms in case["sections"]:
            matches = [
                (n, line)
                for n, line in section_lines(source, title)
                if any(term.casefold() in line.casefold() for term in terms)
            ]
            if not matches:
                print(f"  {source.relative_to(root)} · ## {title}: ingen treff")
                continue
            for number, line in matches:
                print(f"  {source.relative_to(root)}:{number}: {line}")
        for filename in case["captures"]:
            capture = root / "static" / "screenshots" / filename
            print(f"  capture {capture.relative_to(root)} · {png_size(capture)}")


if __name__ == "__main__":
    main()
