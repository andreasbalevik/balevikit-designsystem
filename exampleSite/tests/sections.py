"""Render section contracts with Hugo, independently of the catalogue content."""
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sections = []
        self.images = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section":
            self.sections.append(attrs)
        if tag == "img":
            self.images.append(attrs["src"])
        if "id" in attrs:
            self.ids.append(attrs["id"])


theme = Path(__file__).resolve().parents[2]
with TemporaryDirectory() as tmp:
    site = Path(tmp)
    (site / "themes").mkdir()
    (site / "themes/test").symlink_to(theme, target_is_directory=True)
    (site / "hugo.toml").write_text('theme = "test"\ndefaultContentLanguage = "nb"\n')
    (site / "layouts").mkdir()
    (site / "layouts/home.html").write_text("""
      <section {{ partial "layout/section-attrs.html" (dict
        "id" `a"&b` "class" `c" title="d&<e>`) | safeHTMLAttr }}></section>
      {{ range .Params.sections }}
        {{ partial "patterns/render.html" (merge . (dict "page" $)) }}
      {{ end }}
    """)
    (site / "content").mkdir()
    shutil.copy(theme / "exampleSite/assets/images/photo-walk/water-detail.jpg", site / "content/photo.jpg")
    (site / "content/_index.md").write_text("""---
title: Test
sections:
  - {pattern: fakta, title: Fakta, quiet: true, items: [{label: Tid, value: Nå}]}
  - {pattern: galleri, title: Dag, tinted: true, images: [{src: photo.jpg, alt: Elv}]}
  - {pattern: galleri, title: Natt, dark: true, images: [{src: photo.jpg, alt: Elv}]}
  - {pattern: historie, title: Tur, tone: primary, surface: subtle, dark: true, items: [Elva]}
---
""")
    subprocess.run(["hugo", "--minify", "--disableKinds", "404,taxonomy,term,section,rss,sitemap,robotsTXT"], cwd=site, check=True)
    page = Markup()
    page.feed((site / "public/index.html").read_text())
    escaped, quiet, tinted, dark, explicit = page.sections
    assert escaped == {"id": 'a"&b', "class": 'c" title="d&<e>'}, escaped
    assert "data-surface" not in quiet and "data-color" not in quiet
    assert tinted == {"data-color": "support", "data-surface": "tinted"}
    assert dark == {"data-color": "primary", "data-surface": "dark", "data-color-scheme": "dark"}
    assert explicit == {"data-color": "primary", "data-surface": "subtle"}
    assert len(page.ids) == len(set(page.ids))
    assert len(page.images) == 4 and all((site / "public" / src.lstrip("/")).is_file() for src in page.images)
    print("Section attributes and page bundle galleries passed")
