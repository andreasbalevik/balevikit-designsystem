"""Exercise the release command without writing to the working tree."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as tmp:
    work = Path(tmp)
    (work / "scripts").mkdir()
    script = work / "scripts/release.py"
    shutil.copy(root / "scripts/release.py", script)
    shutil.copy(root / "sites.yml", work)
    shutil.copytree(root / "content", work / "content", ignore=shutil.ignore_patterns("versjoner"))
    (work / "data").mkdir()
    pointer = work / "data/latest.json"
    pointer.write_text('{"latest": 5}')
    content = work / "content"
    (content / "ny-studie.md").write_text("Oppdag nye kapitler automatisk")
    cmd = [sys.executable, str(script)]
    chapter = content / "nettsted.md"
    original = chapter.read_bytes()
    chapter.unlink()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert json.loads(pointer.read_text())["latest"] == 5
    assert not (content / "versjoner/v6").exists()
    chapter.write_bytes(original)
    subprocess.run(cmd, check=True, capture_output=True)
    snapshot = content / "versjoner/v6"
    assert json.loads(pointer.read_text())["latest"] == 6
    assert (snapshot / "nettsted.md").is_file()
    for page in content.glob("*.md"):
        if not page.name.startswith("_"):
            assert page.read_bytes() == (snapshot / page.name).read_bytes(), page.name
    assert json.loads((snapshot / "status.json").read_text())["version"] == 6
    (content / "nettsted.md").write_text("Endret etter utgivelsen")
    frozen = (snapshot / "nettsted.md").read_bytes()
    assert subprocess.run(cmd + ["6"], capture_output=True).returncode != 0
    assert (snapshot / "nettsted.md").read_bytes() == frozen
    assert json.loads(pointer.read_text())["latest"] == 6
    print("Release snapshot and overwrite protection passed")
