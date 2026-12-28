"""Smoke-test p-balevikit kart.py ledger checks without crawling the network."""

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
KART = REPO / "scripts/kart.py"

spec = importlib.util.spec_from_file_location("kart", KART)
kart = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kart)

failures = []


def expect(condition, label):
    print(("PASS " if condition else "FAIL ") + label)
    if not condition:
        failures.append(label)


def check_error(folder, public):
    try:
        kart.check(folder, public)
    except SystemExit as exc:
        return str(exc)
    return ""


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    public = root / "public"
    public.mkdir()
    (public / "index.html").write_text("<main>home</main>")
    folder = root / "inventory"
    folder.mkdir()
    rows = [
        {"source": "https://example.com/", "kind": "page", "target": "/", "proof": "Homepage"},
        {"source": "https://example.com/old", "kind": "page", "target": "omit", "proof": "Retired campaign"},
    ]
    (folder / "source.json").write_text(json.dumps(rows))
    (folder / "map.json").write_text(json.dumps(rows))
    expect(check_error(folder, public) == "", "complete ledger passes")

    unresolved = json.loads(json.dumps(rows))
    unresolved[0]["proof"] = " "
    (folder / "map.json").write_text(json.dumps(unresolved))
    expect("Unresolved" in check_error(folder, public), "missing proof is unresolved")

    missing = json.loads(json.dumps(rows))
    missing[0]["target"] = "/missing/"
    (folder / "map.json").write_text(json.dumps(missing))
    expect("Missing output" in check_error(folder, public), "missing built page is reported")

    (folder / "source.json").write_text("[]")
    (folder / "map.json").write_text("[]")
    expect("Empty inventory" in check_error(folder, public), "empty inventory fails")

if failures:
    print(f"{len(failures)} check(s) failed")
    sys.exit(1)
print("All kart checks passed")
