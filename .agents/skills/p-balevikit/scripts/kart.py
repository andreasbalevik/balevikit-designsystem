"""Collect public HTML pages or verify the resulting migration ledger."""
import argparse
import json
import re
import subprocess
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag, unquote
from urllib.robotparser import RobotFileParser

AGENT = "BalevikitDraft"


class Links(HTMLParser):
    def __init__(self, url):
        super().__init__()
        self.base = url
        self.items = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "base" and a.get("href"):
            self.base = urljoin(self.base, a["href"])
        if tag == "link" and not a.get("hreflang") and a.get("rel") not in ("next", "prev", "canonical"):
            return
        for key in ("href", "src", "action", "poster", "data-src"):
            if key in a and tag not in ("script", "base"):
                value = (a[key] or "").strip()
                if not value.lower().startswith("data:"):
                    self.items.append((tag, urljoin(self.base, value)))


def fetch(url):
    result = subprocess.run([
        "curl", "-q", "--globoff", "--proto", "=https", "--silent", "--show-error",
        "--max-time", "20", "--max-filesize", "5000000", "-A", AGENT,
        "-w", r"\n%{http_code} %{content_type} %{redirect_url}", "--", url
    ], capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace"))
    body, _, meta = result.stdout.rpartition(b"\n")
    return body, meta.decode(errors="replace")


def crawl(start, folder, limit):
    origin = urlsplit(start)
    if origin.scheme != "https" or origin.netloc != origin.hostname:
        raise SystemExit("Use the final public HTTPS URL without credentials or port")
    robots = RobotFileParser()
    body, status = fetch(urljoin(start, "/robots.txt"))
    if not status.startswith(("200 ", "404 ", "410 ")):
        raise SystemExit("robots.txt: " + status)
    robots.parse(body.decode(errors="replace").splitlines() if status.startswith("200 ") else [])
    folder.mkdir(exist_ok=False)
    todo = [urldefrag(start)[0]]
    rows = {}
    edges = []

    def record(source, tag, url):
        edges.append([source, tag, url])
        dest = urldefrag(url)[0]
        u = urlsplit(dest)
        local = (u.scheme, u.netloc) == ("https", origin.netloc)
        page = local and tag in ("a", "area", "iframe", "link", "redirect", "start") and not re.search(
            r"\.(?:jpe?g|png|gif|webp|svg|ico|avif|pdf|zip|mp[34]|mov|docx?|xlsx?)$", u.path, re.I)
        if page and dest not in todo:
            todo.append(dest)
        for key in ([dest, url] if page else [url]):
            rows.setdefault(key, dict(source=key, kind=tag, target="", proof=""))

    record("", "start", start)
    for i, url in enumerate(todo):
        row = rows[url]
        row["kind"] = "page"
        if i >= limit or urlsplit(url).query or re.search(
            r"logout|signout|delete|unsubscribe|wp-admin|cart|checkout", unquote(url), re.I):
            row["status"] = "manual review"
            continue
        if not robots.can_fetch(AGENT, url):
            row["status"] = "robots denied"
            continue
        time.sleep(max(0.5, robots.crawl_delay(AGENT) or 0))
        try:
            body, status = fetch(url)
            row["status"] = status
            if status.startswith("3") and status.split()[-1].startswith("https://"):
                record(url, "redirect", status.split()[-1])
            if not status.startswith(("200 text/html", "200 application/xhtml")):
                continue
            row["file"] = f"{i}.html"
            (folder / row["file"]).write_bytes(body)
            parser = Links(url)
            parser.feed(body.decode("utf-8", errors="replace"))
            parser.close()
            for tag, link in parser.items:
                record(url, tag, link)
        except ValueError as error:
            row["status"] = str(error)
    for name, data in [("links", edges), ("source", list(rows.values())), ("map", list(rows.values()))]:
        (folder / (name + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(len(todo), "page candidates,", len(rows), "unique entries")
    for row in rows.values():
        if row["kind"] == "page" and "file" not in row:
            print(row["source"], row["status"])


def check(folder, public):
    original = json.loads((folder / "source.json").read_text())
    mapped = json.loads((folder / "map.json").read_text())
    missing = {r["source"] for r in original} - {r["source"] for r in mapped}
    errors = ["Removed: " + key for key in sorted(missing)]
    for r in mapped:
        target = r["target"].strip()
        if not target or not r["proof"].strip():
            errors.append("Unresolved: " + r["source"])
        elif target.startswith("/") and not target.startswith("//"):
            path = public / unquote(urlsplit(target).path).lstrip("/")
            if path.is_dir():
                path /= "index.html"
            if not path.resolve().is_relative_to(public.resolve()) or not path.is_file():
                errors.append("Missing output: " + target)
        elif target != "omit" and urlsplit(target).scheme not in ("https", "http", "mailto", "tel"):
            errors.append("Invalid target: " + target)
    if not original or errors:
        raise SystemExit("\n".join(errors) or "Empty inventory")
    print(len(mapped), "entries accounted for. Review evidence, redirects and external links separately.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", type=Path)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--url")
    mode.add_argument("--check", type=Path)
    cli.add_argument("--limit", type=int, default=100)
    args = cli.parse_args()
    if args.url:
        crawl(args.url, args.folder, args.limit)
    else:
        check(args.folder, args.check)
