"""Find candidate within-site comparisons using explicit front-page annotations."""
import re
from pathlib import Path
from analyze_choice_layouts import section_lines


def candidates(folder):
    for file in sorted(folder.glob("*.md")):
        if file.name.startswith("_"):
            continue
        cards, rows = [], []
        for number, line in section_lines(file, "Primitiver"):
            match = re.match(r"^- (\S+)\s+layout=(list|\d+-col-card-grid)(?=\s|$)", line)
            if not match or match[1] in {"header", "footer"}:
                continue
            group = rows if match[2] == "list" else cards
            group.append(f"{match[1]}@{number}")
        yield file.stem, cards, rows


if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[1] / "content" / "patterns"
    sites = list(candidates(folder))
    pairs = [(slug, cards, rows) for slug, cards, rows in sites if cards and rows]
    print(f"{len(sites)} files, {sum(bool(c) for _, c, _ in sites)} with card grids, "
          f"{sum(bool(r) for _, _, r in sites)} with lists, {len(pairs)} with both")
    for slug, cards, rows in pairs:
        print(f"{slug} | {', '.join(cards)} | {', '.join(rows)}")
    print("No matching annotations:", ", ".join(s for s, c, r in sites if not c and not r))
