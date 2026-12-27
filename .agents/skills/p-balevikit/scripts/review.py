"""Check browser review coverage for a built customer site. Never infer taste."""
import argparse
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path

class Sections(HTMLParser):
    """Read top-level main sections and their first h1/h2, as measurePage does."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.sections = []
        self.heading = None
        self.hero = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("section", "header") and self.stack and self.stack[-1] == "main":
            tokens = (attrs.get("class") or "").split()

            def flag(name):
                return name in attrs and attrs[name] not in ("false", "0")

            tone = attrs.get("data-tone") or attrs.get("data-color") or None
            if tone not in ("neutral", "primary", "support"):
                tone = None
            surface = attrs.get("data-surface") or None
            if not surface:
                if flag("data-dark") or attrs.get("data-color-scheme") == "dark" or "dark" in tokens:
                    surface = "dark"
                elif flag("data-tinted") or "tinted" in tokens:
                    surface = "tinted"
                elif flag("data-quiet") or "quiet" in tokens:
                    surface = "subtle"
            self.sections.append({"label": str(len(self.sections)), "tone": tone, "surface": surface})
            if len(self.sections) == 1:
                self.hero = attrs.get("data-hero-variant") or None
        in_section = "main" in self.stack and any(
            item in ("section", "header")
            for item in self.stack[self.stack.index("main") + 1:]
        )
        if tag in ("h1", "h2") and self.sections and self.heading is None and in_section:
            if not self.sections[-1].get("_heading_seen"):
                self.heading = []
                self.sections[-1]["_heading_seen"] = True
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1] == tag:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self.heading is not None:
            self.heading.append(data)

    def handle_endtag(self, tag):
        if tag in ("h1", "h2") and self.heading is not None:
            self.sections[-1]["label"] = "".join(self.heading).strip() or str(len(self.sections) - 1)
            self.heading = None
        if tag in self.stack:
            self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]

    def result(self):
        for section in self.sections:
            section.pop("_heading_seen", None)
        return self.hero, self.sections


def plan(root):
    pages = {}
    for path in sorted(root.rglob("*.html")):
        if path.name == "404.html" or "<main" not in path.read_text():
            continue
        route = "/" + path.relative_to(root).as_posix().removesuffix("index.html")
        parser = Sections()
        parser.feed(path.read_text())
        hero, sections = parser.result()
        pages[route] = dict(build=hashlib.sha256(path.read_bytes()).hexdigest(), hero=hero, sections=sections)
    if not pages:
        raise SystemExit("No customer pages found")
    selected = pages
    if len(pages) > 20:
        groups = {}
        for route in pages:
            groups.setdefault(route.split("/")[1], route)
        selected = groups.values()
    template = {url: dict(**pages[url], views=[], editorial="", visual="", open=[], exceptions={}) for url in selected}
    return {"archetype": [], **template}, pages


def check(root, report):
    required, pages = plan(root)
    if not isinstance(report, dict):
        raise SystemExit("Review must be an object")
    data = dict(report)
    archetypes = data.pop("archetype", None)
    errors = []
    if not isinstance(archetypes, list) or any(not isinstance(a, str) or not a.strip() for a in archetypes):
        errors.append("archetype must be a list of nonblank labels")
    errors.extend(f"Missing route {url}" for url in required.keys() - data.keys() - {"archetype"})
    for url, entry in data.items():
        if not isinstance(entry, dict):
            errors.append(f"{url} is not a page review")
            continue
        actual = pages.get(url)
        if not actual or entry.get("build") != actual["build"]:
            errors.append(f"{url} changed or missing, review again")
        if actual and (
            "hero" not in entry
            or entry["hero"] != actual["hero"]
            or entry.get("sections") != actual["sections"]
        ):
            errors.append(f"{url} hero or sections differ from built HTML")
        if entry.get("open") != [] or any(not isinstance(entry.get(k), str) or not entry[k].strip() for k in ("editorial", "visual")):
            errors.append(f"{url} unresolved or missing editorial/visual review")
        exceptions = entry.get("exceptions")
        if not isinstance(exceptions, dict):
            errors.append(f"{url} exceptions must be an object")
            exceptions = {}
        views = entry.get("views")
        if not isinstance(views, list):
            errors.append(f"{url} views must be a list")
            views = []
        widths = set()
        for view in views:
            if not isinstance(view, dict):
                errors.append(f"{url} view must be an object")
                continue
            width = view.get("width")
            if type(width) is not int or width <= 0:
                errors.append(f"{url} view without a valid width")
                continue
            widths.add(width)
            if view.get("route") != url or (actual and view.get("hero", "missing") != actual["hero"]):
                errors.append(f"{url} {width}px measurement route or hero differs")
            if type(view.get("overflow")) not in (int, float) or view["overflow"] != 0 or view.get("broken") != []:
                errors.append(f"{url} {width}px overflow or unloaded images")
            warnings = view.get("warnings")
            if not isinstance(warnings, list) or any(not isinstance(w, str) or not w.strip() for w in warnings):
                errors.append(f"{url} {width}px missing or invalid warnings")
            else:
                for warning in warnings:
                    reason = exceptions.get(warning)
                    if not isinstance(reason, str) or not reason.strip():
                        errors.append(f"{url} {width}px {warning}")
            surfaces = view.get("surfaces")
            if not isinstance(surfaces, list) or not actual or len(surfaces) != len(actual["sections"]):
                errors.append(f"{url} {width}px missing or inconsistent measured surfaces")
            else:
                for surface, section in zip(surfaces, actual["sections"]):
                    if (
                        not isinstance(surface, dict)
                        or any(k not in surface or surface[k] != section[k] for k in section)
                        or any(
                            not isinstance(surface.get(k), str) or not surface[k].strip()
                            for k in ("bg", "fg")
                        )
                    ):
                        errors.append(f"{url} {width}px missing or inconsistent measured surfaces")
                        break
        if not (any(w <= 430 for w in widths) and any(640 <= w < 1024 for w in widths) and any(w >= 1200 for w in widths)):
            errors.append(f"{url} missing phone, intermediate or desktop evidence")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Review records complete for {len(data)} pages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", action="store_true")
    mode.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.plan:
        print(json.dumps(plan(args.public)[0], indent=2, ensure_ascii=False))
    else:
        check(args.public, json.loads(args.check.read_text()))
