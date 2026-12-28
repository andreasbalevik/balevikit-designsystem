#!/usr/bin/env python3
"""Freeze the current analysis as a published version.

Reads data/latest.json ({"latest": N}), copies all top-level analysis pages and
sites.yml into content/versjoner/v<N+1>/, scaffolds status.json (agent fills
changes/candidates), bumps data/latest.json. Agent then edits status.json,
rebuilds, and the version is published with the site.
"""
import datetime
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
VERSIONS = ROOT / "content" / "versjoner"

DATA.mkdir(exist_ok=True)
latest_file = DATA / "latest.json"
latest = json.loads(latest_file.read_text())["latest"] if latest_file.is_file() else 0
version = latest + 1
if len(sys.argv) > 1:
    version = int(sys.argv[1])

dest = VERSIONS / f"v{version}"
if dest.exists():
    sys.exit(f"content/versjoner/v{version} exists already")
if version != latest + 1:
    sys.exit(f"expected v{latest + 1}")
content = ROOT / "content"
pages = sorted(p for p in content.glob("*.md") if not p.name.startswith("_"))
required = {"recipe.md", "prinsipper.md", "nettsted.md", "brukerreiser.md",
            "informasjonsarkitektur.md", "sidekomposisjon.md", "visuell-identitet.md",
            "komposisjonsvalg.md", "relations.md", "oppskrift.md", "komposisjon.md",
            "seksjonskomposisjoner.md"}
missing = required - {p.name for p in pages}
if missing:
    sys.exit(f"missing release pages: {sorted(missing)}")
dest.mkdir(parents=True)
for page in pages:
    shutil.copy(page, dest / page.name)
shutil.copy(ROOT / "sites.yml", dest / "sites.yml")

# scaffold structured status from prinsipper.md (## P<n> sections; mapping from
# backticked paths in the Balevikit: line, status from the Status: line)
principles = []
text = (ROOT / "content" / "prinsipper.md").read_text()
sections = re.split(r"^## (P\d+)\b", text, flags=re.MULTILINE)
for i in range(1, len(sections), 2):
    pid, body = sections[i], sections[i + 1]
    body = body[: body.index("\n## ") if "\n## " in body else len(body)]
    raw = {m for m in re.findall(r"`([^`]+)`", body) if "/" in m and " " not in m}
    mapping = sorted({("components/" + m if m.startswith("hero/") else m) for m in raw if m.endswith(".html")})
    sline = next((l for l in body.splitlines() if l.startswith("Status:")), "")
    status = "partial" if "delvis" in sline else "covered"
    principles.append({"id": pid, "status": "unchanged", "mapping": mapping, "theme_status": status})

sites = [l for l in (ROOT / "sites.yml").read_text().splitlines() if l.strip().startswith("- slug:") and (ROOT / "content" / "patterns" / (l.split(":", 1)[1].strip() + ".md")).is_file()]
status = {
    "version": version,
    "date": datetime.date.today().isoformat(),
    "sites_analyzed": len(sites),
    "principles": principles,
    "candidates": [],
    "notes": "Fyll inn: nye/endrede/pensjonerte prinsipper siden forrige versjon, nye kandidater med belegg, og hva som gjenstår.",
}
(dest / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
latest_file.write_text(json.dumps({"latest": version, "date": status["date"]}, indent=2) + "\n")
print(f"released v{version}: {len(principles)} principles scaffolded, {len(sites)} sites")
print(f"next: edit {dest}/status.json (status/candidates/notes), then hugo --gc")
