"""Exercise the review gate against measured fixture pages and invalid reports."""

import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REVIEW = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "scripts/review.py"
MEASURE = REPO / "scripts/measure.js"

spec = importlib.util.spec_from_file_location("review", REVIEW)
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


def check(root, report):
    try:
        review.check(root, report)
    except SystemExit as error:
        return str(error)
    return ""


def expect(condition, label):
    print(("PASS " if condition else "FAIL ") + label)
    assert condition


with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    (root / "index.html").write_text(
        '<html data-path="/"><body><main>'
        '<header data-hero-variant="text" data-tone="primary" data-surface="subtle">'
        '<h1>Home</h1></header>'
        '<section data-tone="neutral" data-surface="default"><h2>Choice</h2></section>'
        '</main></body></html>'
    )
    (root / "detail").mkdir()
    (root / "detail/index.html").write_text(
        '<html data-path="/detail/"><body><main>'
        '<header data-hero-variant="text" data-tone="primary" data-surface="subtle">'
        '<h1>Details</h1></header></main></body></html>'
    )
    (root / "plain").mkdir()
    (root / "plain/index.html").write_text(
        '<html data-path="/plain/"><body><main><section><h1>Plain</h1></section>'
        '</main></body></html>'
    )
    (root / "empty").mkdir()
    (root / "empty/index.html").write_text(
        '<html data-path="/empty/"><body><main><p>Plain</p></main></body></html>'
    )
    plan, pages = review.plan(root)
    expect(
        plan["/"]["hero"] == "text"
        and [section["label"] for section in plan["/"]["sections"]] == ["Home", "Choice"],
        "built sections and hero in DOM order",
    )
    expect(
        plan["/empty/"]["hero"] is None and plan["/empty/"]["sections"] == [],
        "pages without hero or sections",
    )
    report = copy.deepcopy(plan)
    report["archetype"] = ["hospitality", "organization"]
    for route, entry in report.items():
        if route == "archetype":
            continue
        entry["editorial"] = "Decision order checked"
        entry["visual"] = "Screens checked"
        file = root / (route.strip("/") + "/index.html" if route != "/" else "index.html")
        entry["views"] = [
            json.loads(subprocess.check_output(["node", str(MEASURE), str(file), str(width)]))
            for width in (390, 895, 1280)
        ]
    expect(not check(root, report), "measured pages, same hero and combined archetypes pass")

    for labels in ([], ["community archive"]):
        expect(not check(root, dict(report, archetype=labels)), "optional or custom archetypes pass")

    cases = [
        ("blank label", lambda p: p.update(archetype=[" "])),
        ("missing route", lambda p: p.pop("/detail/")),
        ("unknown route", lambda p: p.update({"/invented/": copy.deepcopy(p["/"])})),
        ("invented section", lambda p: p["/"]["sections"].append({
            "label": "invented", "tone": "neutral", "surface": "default"
        })),
        ("missing warnings", lambda p: p["/"]["views"][0].pop("warnings")),
        ("missing surfaces", lambda p: p["/"]["views"][0].pop("surfaces")),
        ("wrong surface", lambda p: p["/"]["views"][0]["surfaces"][0].update(surface="dark")),
        ("missing tone with null value", lambda p: p["/plain/"]["views"][0]["surfaces"][0].pop("tone")),
        ("missing surface with null value", lambda p: p["/plain/"]["views"][0]["surfaces"][0].pop("surface")),
        ("missing colors", lambda p: p["/"]["views"][0]["surfaces"][0].pop("bg")),
        ("wrong route", lambda p: p["/"]["views"][0].update(route="/detail/")),
        ("wrong hero", lambda p: p["/"]["views"][0].update(hero="split")),
        ("missing page hero with null value", lambda p: p["/plain/"].pop("hero")),
        ("missing view hero with null value", lambda p: p["/plain/"]["views"][0].pop("hero")),
        ("overflow", lambda p: p["/"]["views"][0].update(overflow=1)),
        ("broken image", lambda p: p["/"]["views"][0].update(broken=["image.jpg"])),
        ("missing width", lambda p: p["/"]["views"][0].pop("width")),
        ("missing intermediate width", lambda p: p["/"]["views"].pop(1)),
        ("open finding", lambda p: p["/"].update(open=["Needs work"])),
        ("unresolved warning", lambda p: p["/"]["views"][0]["warnings"].append("Mixed card orientation: Choice")),
        ("malformed views", lambda p: p["/"].update(views=[None, "a", 1])),
        ("malformed review text", lambda p: p["/"].update(editorial=[])),
        ("stale build", lambda p: p["/"].update(build="old")),
    ]
    for name, change in cases:
        edited = copy.deepcopy(report)
        change(edited)
        expect(bool(check(root, edited)), name + " rejected")

    exception = copy.deepcopy(report)
    exception["/"]["views"][0]["warnings"].append("Mixed card orientation: Choice")
    exception["/"]["exceptions"]["Mixed card orientation: Choice"] = "These blocks form one group."
    expect(not check(root, exception), "reasoned warning accepted")

    report["/"]["views"][0]["warnings"].extend(["Shared surface: Choice", "Circular or duplicate CTA: /"])
    expect(not check(root, report), "legacy observations need no exception")
    brief = root / "BRIEF.md"
    steps = ["/", "/detail/#choice", "/plain/?model=a"]
    brief.write_text('```journeys\n' + json.dumps({"Quote": steps}) + '\n```')
    public = root / "public"
    public.mkdir()
    for page in list(root.iterdir()):
        if page not in (brief, public):
            page.rename(public / page.name)
    report["journeys"] = review.plan(public)[0]["journeys"]
    expect(bool(check(public, report)), "missing journey evidence rejected")
    evidence = report["journeys"]["Quote"]
    evidence.update(followed="Selected A", direct="Opened A", outcome="Subject includes A")
    expect(not check(public, report), "journey evidence accepted")
    evidence["steps"].reverse()
    expect(bool(check(public, report)), "wrong order rejected")
    for n in range(21):
        (public / "detail" / f"{n}.html").write_text("<main></main>")
    brief.write_text('```journeys\n{"Quote":["/detail/20.html"]}\n```')
    expect("/detail/20.html" in review.plan(public)[0], "deep journey page included in large site")
    for invalid in ('{"Quote":["/missing/"]}', '{}', 'broken'):
        brief.write_text('```journeys\n' + invalid + '\n```')
        try:
            review.plan(public)
        except SystemExit:
            continue
        raise AssertionError("invalid brief accepted")
