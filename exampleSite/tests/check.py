"""Check rendered HTML, including links across pages, without network access."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.headings = 0
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "h1":
            self.headings += 1
        if tag in ("a", "img", "script", "link"):
            if tag == "link" and attrs.get("rel") not in ("stylesheet", "preload"):
                return
            key = "href" if tag in ("a", "link") else "src"
            if key in attrs:
                self.links.append(attrs[key])


root = Path(sys.argv[1]).resolve()
pages = {path: Page(path) for path in root.rglob("index.html")
         if path.parent != root / "admin" and "<main" in path.read_text()}
errors = []
if root / "index.html" not in pages:
    sys.exit("Missing home page")
for path, page in pages.items():
    url = "/" + str(path.relative_to(root))
    if page.headings != 1:
        errors.append(f"{url} has {page.headings} h1 elements")
    for name, count in page.ids.items():
        if count > 1:
            errors.append(f"{url} repeats #{name}")
    for href in page.links:
        dest = urlsplit(urljoin(url, href))
        if dest.scheme or dest.netloc:
            continue
        target = root / unquote(dest.path).lstrip("/")
        if target.is_dir():
            target /= "index.html"
        if not target.resolve().is_relative_to(root) or not target.is_file():
            errors.append(f"{url} missing {href}")
        elif dest.fragment and target in pages and unquote(dest.fragment) not in pages[target].ids:
            errors.append(f"{url} missing anchor {href}")
if errors:
    sys.exit("\n".join(errors))
print(f"{len(pages)} pages passed heading, ID and local link checks")
