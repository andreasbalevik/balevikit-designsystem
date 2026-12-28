"""Check the contact form's visible fallback and encoded email subject."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import parse_qs, urlsplit


class ContactPage(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.forms = []
        self.fallbacks = []
        self.fallback = None
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form" and "data-contact-email" in attrs:
            self.forms.append(attrs)
        if tag == "p" and "data-contact-fallback" in attrs:
            self.fallback = {"hidden": "hidden" in attrs, "links": []}
            self.fallbacks.append(self.fallback)
        if tag == "a" and self.fallback is not None:
            self.fallback["links"].append(attrs.get("href"))

    def handle_endtag(self, tag):
        if tag == "p" and self.fallback is not None:
            self.fallback = None


root = Path(sys.argv[1])
pages = []
for path in root.rglob("index.html"):
    if "data-contact-email" in path.read_text():
        pages.append((path, ContactPage(path)))

assert pages, "No rendered contact-email components found"
for path, page in pages:
    assert len(page.forms) == len(page.fallbacks), path
    for form, fallback in zip(page.forms, page.fallbacks):
        assert "hidden" in form, (path, "form should stay hidden until JavaScript initializes")
        assert not fallback["hidden"], (path, "fallback should be visible before JavaScript initializes")
        assert len(fallback["links"]) == 1, (path, fallback)
        link = urlsplit(fallback["links"][0])
        assert link.scheme == "mailto", (path, link)
        assert link.path == form["data-recipient"], (path, link.path, form)
        query = parse_qs(link.query, keep_blank_values=True)
        assert query.get("subject") == [re.sub(r"[\r\n]", " ", form["data-subject"])], (path, query, form)

print(f"{sum(len(page.forms) for _, page in pages)} contact-email forms passed fallback and subject checks")
