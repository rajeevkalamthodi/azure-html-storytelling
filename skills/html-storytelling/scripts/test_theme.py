#!/usr/bin/env python3
"""Verify theme precedence and system changes in an offline deck."""

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def check(page, expected, label):
    actual = page.locator("html").get_attribute("data-theme")
    pressed = page.locator("#themeBtn").get_attribute("aria-pressed")
    assert actual == expected, f"{label}: expected {expected}, got {actual}"
    assert pressed == str(expected == "dark").lower(), f"{label}: incorrect toggle state"


def change_scheme(page, scheme):
    page.evaluate("""() => {
        window.themeChange = new Promise(resolve =>
            window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", resolve, {once: true}));
    }""")
    page.emulate_media(color_scheme=scheme)
    page.evaluate("window.themeChange.then(() => true)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("decks", nargs="*", default=[str(Path(__file__).resolve().parent.parent / "assets/deck-template.html")])
    parser.add_argument("--browser", default="msedge", choices=["msedge", "chrome", "chromium"])
    args = parser.parse_args()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(**({"channel": args.browser} if args.browser != "chromium" else {}))
        for deck in args.decks:
            url = Path(deck).resolve().as_uri()
            for initial, other in [("light", "dark"), ("dark", "light")]:
                context = browser.new_context(color_scheme=initial)
                page = context.new_page()
                page.goto(url)
                check(page, initial, f"{deck}: {initial} system default")
                change_scheme(page, other)
                check(page, other, f"{deck}: system change")
                page.locator("#themeBtn").click()
                check(page, initial, f"{deck}: manual toggle")
                change_scheme(page, initial)
                change_scheme(page, other)
                check(page, initial, f"{deck}: manual choice resists system changes")
                page.reload()
                check(page, initial, f"{deck}: saved choice survives reload")
                page.goto(url + f"?theme={other}")
                check(page, other, f"{deck}: URL overrides saved choice")
                change_scheme(page, initial)
                check(page, other, f"{deck}: URL choice resists system changes")
                page.goto(url + "?theme=invalid")
                check(page, initial, f"{deck}: invalid URL uses saved choice")
                context.close()

            context = browser.new_context(color_scheme="dark")
            page = context.new_page()
            page.goto(url)
            page.evaluate("localStorage.setItem('deck-theme:' + location.pathname, 'invalid')")
            page.goto(url + "?theme=invalid")
            check(page, "dark", f"{deck}: invalid choices use system")
            change_scheme(page, "light")
            check(page, "light", f"{deck}: invalid choices still follow system changes")
            context.close()

            context = browser.new_context(color_scheme="dark")
            page = context.new_page()
            page.add_init_script('Object.defineProperty(window, "localStorage", {get() { throw new Error("blocked"); }});')
            page.goto(url)
            check(page, "dark", f"{deck}: blocked storage uses system")
            page.locator("#themeBtn").click()
            change_scheme(page, "light")
            change_scheme(page, "dark")
            check(page, "light", f"{deck}: blocked storage keeps manual choice for view")
            context.close()
            print(f"PASS: {deck}")
        browser.close()


if __name__ == "__main__":
    main()
