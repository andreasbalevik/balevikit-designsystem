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


def journeys_from(brief):
    """Keep prose-only briefs compatible. Fail on incomplete journey blocks."""
    lines = brief.read_text().splitlines()
    starts = [i for i, line in enumerate(lines) if line.strip() == "```journeys"]
    if not starts:
        return {}
    if len(starts) != 1:
        raise SystemExit(f"{brief}: expected one journeys block")
    start = starts[0] + 1
    try:
        end = next(i for i in range(start, len(lines)) if lines[i].strip() == "```")
        journeys = json.loads("\n".join(lines[start:end]))
    except (StopIteration, ValueError) as exc:
        raise SystemExit(f"{brief}: invalid or unclosed journeys block {exc}")
    if not isinstance(journeys, dict) or not journeys:
        raise SystemExit(f"{brief}: expected named journeys")
    for name, steps in journeys.items():
        if not name.strip() or not isinstance(steps, list) or not steps or any(
            not isinstance(step, str) or not step.startswith("/") or step.startswith("//")
            for step in steps
        ):
            raise SystemExit(f"{brief}: invalid local steps for {name!r}")
    return journeys


def plan(root, brief=None):
    default = root.resolve().parent / "BRIEF.md"
    journeys = journeys_from(brief or default) if brief or default.is_file() else {}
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
    selected = dict.fromkeys(selected)
    for name, steps in journeys.items():
        for step in steps:
            route = step.split("#", 1)[0].split("?", 1)[0]
            if route not in pages:
                raise SystemExit(f"{name}: missing journey route {step}")
            selected[route] = None
    template = {url: dict(**pages[url], views=[], editorial="", visual="", open=[], exceptions={}) for url in selected}
    if journeys:
        template["journeys"] = {
            name: dict(steps=steps, followed="", direct="", outcome="")
            for name, steps in journeys.items()
        }
    return {"archetype": [], **template}, pages


def check(root, report, brief=None):
    required, pages = plan(root, brief)
    if not isinstance(report, dict):
        raise SystemExit("Review must be an object")
    data = dict(report)
    archetypes = data.pop("archetype", None)
    errors = []
    expected = required.pop("journeys", {})
    recorded = data.pop("journeys", {})
    if not isinstance(recorded, dict) or recorded.keys() != expected.keys():
        errors.append("Journey names differ from brief")
    else:
        for name, journey in recorded.items():
            if not isinstance(journey, dict) or journey.get("steps") != expected[name]["steps"]:
                errors.append(f"{name}: journey steps differ from brief")
            elif any(not isinstance(journey.get(k), str) or not journey[k].strip()
                     for k in ("followed", "direct", "outcome")):
                errors.append(f"{name}: missing journey evidence")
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
                    if warning.startswith(("Shared surface: ", "Circular or duplicate CTA: ")):
                        continue  # Older measurements used warnings for these observations.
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
    parser.add_argument("--brief", type=Path, help="Defaults to BRIEF.md next to the build directory")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", action="store_true")
    mode.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.plan:
        print(json.dumps(plan(args.public, args.brief)[0], indent=2, ensure_ascii=False))
    else:
        check(args.public, json.loads(args.check.read_text()), args.brief)
