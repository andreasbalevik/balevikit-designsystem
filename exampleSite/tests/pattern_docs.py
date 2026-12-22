"""Validate the generated documentation as static pages without JavaScript."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class Index(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.feed(file.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and "pd-row" in attrs.get("class", "").split():
            key = attrs["id"]
            assert attrs["href"] == f"/patterns/{key}/", key
            self.ids.add(key)


root = Path(sys.argv[1]) / "patterns"
patterns = Index(root / "index.html").ids
assert len(patterns) >= 25
assert patterns == {p.name for p in root.iterdir() if p.is_dir()}
for pattern in patterns:
    folder = root / pattern
    overview = (folder / "index.html").read_text()
    code = (folder / "kode/index.html").read_text()
    checks = (folder / "tilgjengelighet/index.html").read_text()
    assert overview.count('pd-preview') == 1, pattern
    assert 'Velg <a' in overview and 'Når passer mønsteret?' in overview, pattern
    assert 'pd-code' in code and 'pd-preview' not in code, pattern
    assert 'Sjekk i dette mønsteret' in checks and 'pd-preview' not in checks, pattern
    for html in (overview, code, checks):
        assert 'pd-tabs' in html and '/catalog/docs' in html, pattern
        assert html.count('aria-current=page') >= 2, pattern
print(f"{len(patterns)} pattern overviews, code pages and accessibility guides passed")
