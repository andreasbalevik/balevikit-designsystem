#!/usr/bin/env python3
"""Pending-site detector for the design-patterns research trigger.

Reads sites.yml (small hand parser, no PyYAML needed) and reports enabled
sites without a content/patterns/<slug>.md file, plus stale analyses
(older than --max-age-days, default 180). Exit 1 when anything is pending
or stale, so `make pending` doubles as a trigger check.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_sites(path: Path):
    sites, current = [], None
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if line.startswith("- slug:"):
            current = {"slug": line.split(":", 1)[1].strip()}
            sites.append(current)
        elif current is not None and ":" in line and not line.startswith("#"):
            key, _, value = line.partition(":")
            current[key.strip()] = value.strip()
    return sites


def analysed_at(pattern_file: Path):
    match = re.search(r"^analysed_at:\s*(\d{4}-\d{2}-\d{2})", pattern_file.read_text(), re.MULTILINE)
    return match.group(1) if match else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-age-days", type=int, default=180)
    args = parser.parse_args()

    sites = load_sites(ROOT / "sites.yml")
    today = datetime.date.today()
    pending, stale, done, noshot = [], [], [], []
    for site in sites:
        if site.get("enabled") != "true":
            continue
        pattern = ROOT / "content" / "patterns" / f"{site['slug']}.md"
        if not pattern.is_file():
            pending.append(site)
            continue
        stamp = analysed_at(pattern)
        if stamp:
            age = (today - datetime.date.fromisoformat(stamp)).days
            if age > args.max_age_days:
                stale.append((site, stamp, age))
                continue
        if site.get("screenshots") == "blocked":
            done.append(site["slug"])
            continue
        for variant in ("desktop", "mobile"):
            if not (ROOT / "static" / "screenshots" / f"{site['slug']}-{variant}.png").is_file():
                noshot.append((site, variant))
                break
        else:
            manifest = ROOT / "static" / "screenshots" / f"{site['slug']}.manifest.json"
            if not manifest.is_file():
                noshot.append((site, "subpages-manifest"))
            else:
                done.append(site["slug"])

    known = {s["slug"] for s in sites}
    orphans = sorted(p.stem for p in (ROOT / "content" / "patterns").glob("*.md")
                     if p.stem not in known and p.stem != "_index")

    print(f"sites: {len(sites)}  analysed+fresh: {len(done)}  pending: {len(pending)}  stale: {len(stale)}  no-screenshot: {len(noshot)}")
    for site in pending:
        print(f"PENDING  {site['slug']:25s} {site.get('url', '')}")
    for site, stamp, age in stale:
        print(f"STALE    {site['slug']:25s} analysed {stamp} ({age}d ago)")
    for site, variant in noshot:
        if variant == "subpages-manifest":
            print(f"NOSHOT   {site['slug']:25s} missing screenshots/{site['slug']}.manifest.json (run node scripts/screenshots/capture.mjs --slug {site['slug']} --subpages-only)")
        else:
            print(f"NOSHOT   {site['slug']:25s} missing screenshots/{site['slug']}-{variant}.png (run node scripts/screenshots/capture.mjs --slug {site['slug']})")
    for slug in orphans:
        print(f"ORPHAN   patterns/{slug}.md has no sites.yml entry")
    bad_status = validate_status()
    if bad_status:
        print(f"STATUS    {bad_status}")
    return 1 if pending or stale or noshot or bad_status else 0


def validate_status():
    """Latest release status.json must match scripts/status-schema.json (core rules)."""
    latest_file = ROOT / "data" / "latest.json"
    if not latest_file.is_file():
        return "data/latest.json missing (run make release)"
    try:
        latest = json.loads(latest_file.read_text())["latest"]
        status = json.loads((ROOT / "content" / "versjoner" / f"v{latest}" / "status.json").read_text())
    except (KeyError, ValueError, OSError) as e:
        return f"unreadable release v{latest}: {e}"
    for key in ("version", "date", "sites_analyzed", "principles", "candidates", "notes"):
        if key not in status:
            return f"v{latest}/status.json: missing '{key}'"
    if status["version"] != latest:
        return f"v{latest}/status.json: version mismatch"
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", status.get("date", "")):
        return f"v{latest}/status.json: bad date"
    for pr in status["principles"]:
        if not re.fullmatch(r"P\d+", pr.get("id", "")):
            return f"v{latest}/status.json: bad principle id {pr.get('id')!r}"
        if pr.get("status") not in ("new", "changed", "unchanged", "retired"):
            return f"v{latest}/status.json: bad status for {pr.get('id')}"
        if not isinstance(pr.get("mapping"), list):
            return f"v{latest}/status.json: mapping must be a list for {pr.get('id')}"
    return None


if __name__ == "__main__":
    sys.exit(main())
