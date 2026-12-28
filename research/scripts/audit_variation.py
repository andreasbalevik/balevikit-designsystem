"""Check composition claims against recorded front-page flows, without fetching sites."""
from collections import Counter
from pathlib import Path
import re

PATTERNS = Path(__file__).resolve().parents[1] / "content" / "patterns"


def inspect_page(text):
    flow = re.search(r"^## Flyt\s*\n([^\n]+)", text, re.M).group(1)
    sections = [name.strip() for name in flow.split(">")]
    primitives = text.split("## Primitiver", 1)[1].split("\n## ", 1)[0]
    layouts = dict(re.findall(r"^- (\S+) layout=(\S+)", primitives, re.M))
    # Preserve explicit wide grid widths even when the vocabulary has no layout code.
    for name, cols in re.findall(r"^- (\S+) desktop_columns=(\d+)", primitives, re.M):
        layouts[name] = f"{cols}-column"
    shell = ("header", "footer", "mega-nav")
    body = [name for name in sections if not name.startswith(shell)]
    pairs = []
    for left, right in zip(sections, sections[1:]):
        if any(name.startswith(shell) for name in (left, right)):
            continue
        # Join by exact section name only. Never skip over an unknown neighbour.
        if left in layouts and right in layouts:
            pairs.append((left, right, layouts[left] == layouts[right]))
    anatomy = text.split("## Anatomi", 1)[-1].split("\n## ", 1)[0]
    heroes = re.findall(r"^- (hero\S*) .*?ctas=(\d+)", anatomy, re.M)
    expected = None
    if pairs and len(pairs) == len(body) - 1:
        # Expected equal neighbours under a random permutation of this page.
        counts = Counter(layouts[name] for name in body)
        expected = sum(n * (n - 1) for n in counts.values()) / len(body)
    return set(layouts.values()), pairs, heroes, expected


def main():
    pages = measured = repeats = total = same = split = grid = hero = cards = 0
    complete = observed = transitions = 0
    baseline = 0.0
    for path in sorted(PATTERNS.glob("[!_]*.md")):
        layouts, pairs, heroes, expected = inspect_page(path.read_text())
        matches = [f"{a} → {b}" for a, b, equal in pairs if equal]
        if expected is not None:
            complete += 1
            observed += len(matches)
            transitions += len(pairs)
            baseline += expected
        pages += 1
        measured += bool(pairs)
        repeats += bool(matches)
        total += len(pairs)
        same += len(matches)
        split += "2-col-split" in layouts
        grid += "3-col-card-grid" in layouts
        hero += any(int(n) <= 2 for _, n in heroes)
        cards += any("card" in name and int(n) <= 2 for name, n in heroes)
        print(path.stem, f"{len(matches)}/{len(pairs)}" if pairs else "ukjent", *matches, heroes)
    print(f"Todelt {split}/{pages}, trekolonne {grid}/{pages}, hero* ≤2 inkludert kort {hero}/{pages} (korttreff {cards})")
    print(f"Samme layout i {same}/{total} målbare nabopar på {repeats}/{measured} målbare sider")
    print(f"{complete} komplette sider: {observed}/{transitions} like par, tilfeldig forventning {baseline:.2f}")


if __name__ == "__main__":
    main()
