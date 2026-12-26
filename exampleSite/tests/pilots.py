"""Build each independent site against the pinned example dependencies."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

example = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("destination", type=Path, help="New directory for the three sites")
output = parser.parse_args().destination.resolve()
output.mkdir(parents=True, exist_ok=False)
for name in ("bil", "camp", "fag"):
    source = example / "pilots" / name
    with TemporaryDirectory() as tmp:
        project = Path(tmp)
        shutil.copytree(source, project, dirs_exist_ok=True)
        (project / "themes").mkdir()
        (project / "themes/balevikit-designsystemet").symlink_to(example.parent)
        (project / "node_modules").symlink_to(example / "node_modules")
        shutil.copytree(example / "assets/css/profiles", project / "assets/css/profiles")
        config = (example / "hugo.toml").read_text().split("[[menus.main]]")[0]
        config = "\n".join(line for line in config.splitlines()
                           if not line.startswith(("title =", "themesDir =", "  design_profile =", "[params]")))
        (project / "hugo.toml").write_text(config + "\n")
        dest = output / name
        subprocess.run(["hugo", "--config", "hugo.toml,site.toml", "--minify",
                        "--destination", str(dest)], cwd=project, check=True)
        subprocess.run([sys.executable, str(example / "tests/check.py"), str(dest)], check=True)
