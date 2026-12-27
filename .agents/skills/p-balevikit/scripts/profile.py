"""Install a single Theme Builder export in a fresh starter."""
import json
from pathlib import Path
import re
import sys

config = json.loads(Path(sys.argv[1]).read_text())
themes = config.get("themes", {})
if len(themes) != 1:
    sys.exit("Export exactly one customer theme")
name, theme = next(iter(themes.items()))
if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
    sys.exit("Use a lowercase theme name with letters, digits or hyphens")
required = {"primary", "neutral", "support"}
if not required.issubset(theme.get("colors", {})):
    sys.exit("Theme Builder must include primary, neutral and support")
config["output"] = [{"type": "css", "dir": "assets/css/profiles"}]
Path("designsystemet.config.json").write_text(json.dumps(config, indent=2) + "\n")
print(name)
