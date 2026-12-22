"""Check the example link compositions in the compiled HTML."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class LinkPage(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.section = None
        self.links = {}
        self.headings = []
        self.dates = []
        self.images = []
        self.code = []
        self.in_code = False
        self.feed(page.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section":
            self.section = attrs.get("id")
            self.links[self.section] = []
        if tag == "a" and self.section:
            self.links[self.section].append(attrs["href"])
        if tag == "h2" and self.section:
            self.headings.append(self.section)
        if tag == "time" and self.section:
            self.dates.append(attrs["datetime"])
        if tag == "img" and self.section in ("start", "motiv", "etterpa"):
            assert attrs["alt"].strip() and attrs["sizes"] and attrs["srcset"], attrs
            self.images.append(self.section)
        if tag == "code":
            self.code.append("")
            self.in_code = True

    def handle_data(self, data):
        if self.in_code:
            self.code[-1] += data

    def handle_endtag(self, tag):
        if tag == "section":
            self.section = None
        if tag == "code":
            self.in_code = False


root = Path(sys.argv[1])
guide = LinkPage(root / "veiviser/index.html")
def catalogue_example(pattern):
    page = root / "patterns" / pattern
    overview = LinkPage(page / "index.html")
    code = LinkPage(page / "kode/index.html")
    return overview.links, code.code

assert guide.headings == ["tema", "eksempler", "detaljer", "detaljer", "detaljer", "bygg"], guide.headings
assert guide.links["tema"] == [
    "/patterns/budskap/", "/bilder/", "/patterns/malgrupper/", "/patterns/snarveier/",
    "/patterns/fakta/", "/patterns/svar/", "/patterns/historie/", "/patterns/handling/",
]
assert len(guide.links["eksempler"]) == 3
assert len(guide.links["detaljer"]) == 9
assert guide.links["bygg"][0] == "/landingsside/"
for section, pattern in [("tema", "lenkenett"), ("detaljer", "lenkespalter"), ("bygg", "hovedvalg")]:
    links, snippets = catalogue_example(pattern)
    assert links[section] == guide.links[section], section
    assert any("sections:" in code and f"pattern: {pattern}" in code for code in snippets), pattern
print("Link compositions, heading groups, reading order and YAML examples passed")

photos = LinkPage(root / "fotoguide/index.html")
assert photos.headings == ["start", "turer", "motiv", "etterpa"]
assert photos.dates == ["2027-04-18", "2027-05-02", "2027-05-23"]
assert photos.images == ["start"] * 3 + ["motiv"] * 2 + ["etterpa"] * 2
for section, pattern, count in [("start", "hovedsak", 3), ("turer", "kalender", 3),
                                ("motiv", "bildetema", 4), ("etterpa", "bildeliste", 2)]:
    assert len(photos.links[section]) == count
    links, snippets = catalogue_example(pattern)
    assert links[section] == photos.links[section]
    assert any("sections:" in code and f"pattern: {pattern}" in code for code in snippets), pattern
print("Photo compositions, calendar dates, responsive images and catalogue examples passed")
