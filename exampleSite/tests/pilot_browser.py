"""Check built pilot pages and one keyboard journey per site. Requires Playwright."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import sync_playwright


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def examine(browser, directory, target):
    handler = partial(Quiet, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            for width in (390, 895, 1280):
                page = browser.new_page(viewport={"width": width, "height": 900})
                page.route("https://**/*", lambda route: route.abort())
                for path in sorted(directory.rglob("index.html")):
                    parent = path.parent.relative_to(directory)
                    if "admin" in parent.parts:
                        continue
                    url = base + "/" + (parent.as_posix() + "/" if parent.parts else "")
                    assert page.goto(url).ok, url
                    page.evaluate("document.fonts.ready")
                    assert page.locator("main h1").count() == 1, url
                    assert page.locator('link[href*="designsystemet-"]').count(), url
                    assert not page.locator('a[href^="https://example.invalid"]').count(), url
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (url, width)
                page.goto(base + "/")
                link = page.locator(f'main a[href="{target}"]').first
                link.wait_for(timeout=3000)
                print(directory.name, width, "link y", round(link.bounding_box()["y"]))
                for _ in range(60):
                    if link.evaluate("el => el === document.activeElement"):
                        break
                    page.keyboard.press("Tab")
                else:
                    raise AssertionError((directory, width, target))
                page.keyboard.press("Enter")
                page.wait_for_url(base + target, timeout=4000)
                page.close()
        finally:
            server.shutdown()


with sync_playwright() as app:
    browser = app.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    for site, target in [("bil", "/etterkontroll/"), ("camp", "/overnatting/hytte/"),
                         ("fag", "/arbeider/sikt-ki/")]:
        examine(browser, Path(sys.argv[1]) / site, target)
    browser.close()
