"""Run with Playwright and Chromium against a served exampleSite."""
import os
import re
import sys
from urllib.parse import urljoin

from playwright.sync_api import sync_playwright


def luminance(rgb):
    channels = [int(c) / 255 for c in re.fullmatch(r"rgb\((\d+), (\d+), (\d+)\)", rgb).groups()]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return sum(weight * c for weight, c in zip((0.2126, 0.7152, 0.0722), linear))


def contrast(button):
    colors = button.evaluate("""el => {
        const style = getComputedStyle(el);
        return [style.color, style.backgroundColor];
    }""")
    low, high = sorted(map(luminance, colors))
    return (high + 0.05) / (low + 0.05)


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
    page = browser.new_page()
    ratios = []
    for profile in ("kunde", "verksted"):
        page.goto(urljoin(sys.argv[1], "/komponenter/"))
        primary = '#flater [data-color="primary"][data-surface="strong"]'
        before = page.locator(primary).evaluate("el => getComputedStyle(el).backgroundColor")
        page.select_option("#profile", profile)
        if profile == "verksted":
            page.wait_for_function(
                "([selector, color]) => getComputedStyle(document.querySelector(selector)).backgroundColor !== color",
                arg=[primary, before],
            )
        for surface in ("strong", "dark"):
            sample = page.locator(f'#flater [data-surface="{surface}"]').first
            for tone in ("primary", "neutral", "support"):
                sample.evaluate("(el, tone) => el.dataset.color = tone", tone)
                for variant in ("primary", "secondary"):
                    button = sample.locator(f'.ds-button[data-variant="{variant}"]')
                    page.mouse.move(0, 0)
                    normal = contrast(button)
                    button.hover()
                    hover = contrast(button)
                    page.mouse.down()
                    active = contrast(button)
                    page.mouse.move(0, 0)
                    page.mouse.up()
                    for state, ratio in zip(("normal", "hover", "active"), (normal, hover, active)):
                        if ratio < 4.5:
                            sys.exit(f"{profile} {tone}/{surface} {variant} {state}: {ratio:.2f}:1")
                        ratios.append(ratio)
    browser.close()
    print(f"{len(ratios)} button states passed. Minimum contrast {min(ratios):.2f}:1")
