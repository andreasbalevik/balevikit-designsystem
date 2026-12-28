"""Validate the principle handoff, component mappings and rendered task alternatives."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parents[1]
theme = root.parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("page", nargs="?", type=Path, help="Built catalogue task page")
parser.add_argument("--sync-principles", action="store_true", help="Update the theme copy from the living research principles")
args = parser.parse_args()

source_url = "https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/"
_, front_matter, body = (root / "content/prinsipper.md").read_text().split("---\n", 2)
title = re.search(r"^title: (.+)$", front_matter, re.M).group(1)
body = re.sub(r"\]\((?:\.\.)?/([a-z][a-z0-9-]*)/\)", rf"]({source_url}\1.md)", body)
expected = (
    "<!-- Generated from research/content/prinsipper.md. Run make principles-sync at the repository root. -->\n\n"
    f"# {title}\n\n"
    f"Dette er en kopi av [de løpende forskningsprinsippene]({source_url}prinsipper.md). "
    "Merkingen V7 viser hvilket arbeid rådene kommer fra. Status og begrensninger står ved hvert råd. "
    "Kildelenkene går til researchmappen i Balevikit. Lokalt arbeid blir tilgjengelig der når det publiseres.\n"
    + body
)
snapshot = theme / "PRINSIPPER.md"
if args.sync_principles:
    if not snapshot.is_file() or snapshot.read_text() != expected:
        snapshot.write_text(expected)
elif not snapshot.is_file() or snapshot.read_text() != expected:
    sys.exit("Temaprinsippene er utdaterte. Kjør python3 scripts/check_designsystem.py --sync-principles")
print("Temaprinsippene samsvarer med det levende forskningsgrunnlaget")

version = json.loads((root / "data/latest.json").read_text())["latest"]
status = json.loads((root / f"content/versjoner/v{version}/status.json").read_text())
for principle in status["principles"]:
    for part in principle["mapping"]:
        if not (theme / "layouts/partials" / part).is_file():
            sys.exit(f"{principle['id']} mangler {part}")
print(f"v{version}: komponentstier kontrollert i {theme.name}")


class TaskExamples(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.examples = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and attrs.get("id", "").startswith("sykkelhjelp"):
            self.current = attrs["id"]
            self.examples[self.current] = []
        if self.current and tag == "a":
            self.examples[self.current].append(attrs["href"])

    def handle_endtag(self, tag):
        if tag == "section":
            self.current = None


if args.page:
    parser = TaskExamples()
    page = args.page
    # Older callers supply the catalogue index instead of the task page.
    tasks = page.parent / "oppgaver/index.html"
    if page.name == "index.html" and page.parent.name == "patterns" and tasks.is_file():
        page = tasks
    parser.feed(page.read_text())
    links = parser.examples.get("sykkelhjelp", [])
    if len(set(links)) != 3 or any(parser.examples.get("sykkelhjelp-" + v) != links for v in ("open", "rows", "responsive")):
        sys.exit("Alle fire oppgavevarianter må vise de samme tre målene i samme rekkefølge.")
    print("Fire oppgavevarianter med samme lenkemål i samme rekkefølge")
