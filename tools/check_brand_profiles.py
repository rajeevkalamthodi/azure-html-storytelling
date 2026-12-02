#!/usr/bin/env python3
"""Browser regression checks for brand selection, contrast and GitHub page mode.

Uses the existing render-check dependencies.
Usage: python tools/check_brand_profiles.py [--browser msedge|chromium]
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import tempfile
from pathlib import Path

from build_example import EXAMPLES, GITHUB_EXAMPLES, example_html

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "html-storytelling"


def contrast(fg: list[int], bg: list[int]) -> float:
    def luminance(rgb: list[int]) -> float:
        linear = [v / 255 / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in rgb]
        return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))
    a, b = sorted((luminance(fg), luminance(bg)))
    return (b + 0.05) / (a + 0.05)


def check_icons() -> None:
    spec = importlib.util.spec_from_file_location("icon_builder", SKILL / "scripts" / "build_icon_sprite.py")
    assert spec and spec.loader
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    symbol = builder.to_symbol(b'<svg viewBox="0 0 24 24"><path d="M0 0H24V24Z"/></svg>',
                               "gh-test", "octicon:test-24", currentcolor_wrap=True)
    sprite = builder.sprite_html({"gh-test": symbol})
    assert "MIT License" in sprite and "Copyright (c) 2026 GitHub Inc." in sprite
    retained = {m.group(1): m.group(0) for m in builder.SYMBOL_RE.finditer(sprite)}
    assert "MIT License" in builder.sprite_html(retained), "reinjection lost the license"
    assert "MIT License" not in builder.sprite_html({}), "unrelated sprites gained Octicons attribution"
    icon_map = json.loads((SKILL / "assets" / "icon-map.default.json").read_text(encoding="utf-8"))
    for name in EXAMPLES:
        path = ROOT / "examples" / name
        if not path.exists():
            raise AssertionError(f"{name} missing: run tools/build_example.py")
        before, embedded, after = builder.split_deck(path.read_text(encoding="utf-8"))
        symbols = {m.group(1): m.group(0) for m in builder.SYMBOL_RE.finditer(embedded)}
        for icon in builder.referenced_ids(before + after):
            source = icon_map.get(icon, "")
            if not source.startswith("octicon:"):
                continue
            _, glyph, size = source.split(":")
            assert icon in symbols, (name, "missing Octicon", icon)
            assert f'icons/{glyph}-{size}.svg"' in symbols[icon], (name, icon, "incorrect source")
            assert 'viewBox=' in symbols[icon] and 'currentColor' in symbols[icon], (name, icon)
        assert "MIT License" in embedded, (name, "missing Octicons notice")


def main() -> None:
    from playwright.sync_api import sync_playwright

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--browser", default="msedge")
    args = ap.parse_args()
    check_icons()
    renderer_spec = importlib.util.spec_from_file_location("renderer", SKILL / "scripts" / "render_check.py")
    assert renderer_spec and renderer_spec.loader
    renderer = importlib.util.module_from_spec(renderer_spec)
    renderer_spec.loader.exec_module(renderer)
    tokens = json.loads((SKILL / "assets" / "primer-primitives.json").read_text(encoding="utf-8"))
    with sync_playwright() as pw, tempfile.TemporaryDirectory(prefix="story-brand-") as temp:
        options = {} if args.browser == "chromium" else {"channel": args.browser}
        browser = pw.chromium.launch(**options)
        context = browser.new_context(viewport={"width": 1366, "height": 768}, reduced_motion="reduce")
        page = context.new_page()
        external: list[str] = []
        errors: list[str] = []
        page.on("request", lambda request: external.append(request.url)
                if not request.url.startswith(("file:", "data:", "about:", "blob:")) else None)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        for name in EXAMPLES:
            authored = "github" if name in GITHUB_EXAMPLES else "azure"
            url = (ROOT / "examples" / name).as_uri()
            for query, expected in (("", authored), ("?brand=github", "github"),
                                    ("?brand=azure", "azure"), ("?brand=invalid", authored)):
                page.goto(url + query)
                page.wait_for_function("window.deck && deck.count() > 0")
                assert page.locator("html").get_attribute("data-brand") == expected
                if expected == "github":
                    assert page.locator(".slide").first.evaluate(
                        "s => getComputedStyle(s, '::before').backgroundColor") == "rgb(15, 191, 62)"
                else:
                    assert page.locator("body").evaluate("b => getComputedStyle(b).backgroundColor") == "rgb(242, 246, 250)"
                if authored == "github":
                    assert_roles(page, [
                        (".gh-art .tile:not(.accent)", "fill", "--surface"),
                        (".gh-art .tile.accent", "fill", "--az-soft"),
                        (".gh-art .route", "stroke", "--az"),
                        (".gh-pillars span", "color", "--ink-2"),
                    ])
                    page.evaluate("deck.go(deck.count() - 1)")
                    page.wait_for_timeout(120)
                    layout = page.evaluate(renderer.PROBE_JS)
                    problems = {key: layout[key] for key in renderer.ERROR_KEYS + renderer.WARN_KEYS if layout.get(key)}
                    assert not problems, (name, query, "reference layout", problems)
                    page.evaluate("deck.go(0)")
            page.goto(url + "?brand=github&theme=light")
            count, ids = page.evaluate("[deck.count(), deck.ids()]")
            for theme in ("light", "dark"):
                if theme == "dark":
                    page.locator("#themeBtn").click()
                page.wait_for_function("theme => document.documentElement.dataset.theme === theme", arg=theme)
                assert page.locator("html").get_attribute("data-theme") == theme
                assert page.locator("html").get_attribute("data-brand") == "github"
                assert page.evaluate("[deck.count(), deck.ids()]") == [count, ids]
                expected_tokens = tokens["common"] | tokens["themes"][theme]
                actual_tokens = page.evaluate("""keys => Object.fromEntries(keys.map(key =>
                  [key, getComputedStyle(document.documentElement).getPropertyValue(key).trim()]))""",
                                             list(expected_tokens))
                assert actual_tokens == expected_tokens, (name, theme, "Primer token drift")
                assert_roles(page, [
                    ("body", "backgroundColor", "--bgColor-muted"),
                    (".slide", "backgroundColor", "--bgColor-default"),
                    ("body", "color", "--fgColor-default"),
                    (".lede", "color", "--fgColor-muted"),
                    (".slide", "borderTopColor", "--borderColor-default"),
                    ("#next", "backgroundColor", "--button-primary-bgColor-rest"),
                ])
                colors = page.evaluate("""() => {
                  const rgb = value => value.match(/[\\d.]+/g).slice(0, 3).map(Number);
                  const slide = document.querySelector('.slide');
                  const bg = rgb(getComputedStyle(slide).backgroundColor);
                  const pairs = ['h1', 'h1 b', 'h2', '.lede', '.eyebrow', '.src', 'svg.dia text.lbl']
                    .map(selector => slide.querySelector(selector)).filter(Boolean)
                    .map(el => [rgb(el instanceof SVGElement ? getComputedStyle(el).fill : getComputedStyle(el).color), bg]);
                  const next = document.querySelector('#next');
                  pairs.push([rgb(getComputedStyle(next).color), rgb(getComputedStyle(next).backgroundColor)]);
                  return pairs;
                }""")
                for fg, bg in colors:
                    assert contrast(fg, bg) >= 4.5, (name, theme, fg, bg, contrast(fg, bg))
                assert_roles(page, [
                    ("#prev", "backgroundColor", "--button-default-bgColor-disabled"),
                    ("#prev", "color", "--button-default-fgColor-disabled"),
                ])
                page.locator("#next").hover()
                assert_roles(page, [("#next", "backgroundColor", "--button-primary-bgColor-hover")])
                page.mouse.down()
                assert_roles(page, [("#next", "backgroundColor", "--button-primary-bgColor-active")])
                page.mouse.move(0, 0)
                page.mouse.up()
                page.evaluate("deck.go(0)")
                page.locator("#next").focus()
                page.keyboard.press("Shift+Tab")
                page.keyboard.press("Tab")
                assert page.evaluate("document.activeElement.id") == "next"
                assert_roles(page, [("#next", "outlineColor", "--focus-outlineColor")])
                assert page.locator("#next").evaluate("el => parseFloat(getComputedStyle(el).outlineWidth)") >= 2
                page.keyboard.press("m")
                current = page.locator("#menu .item[aria-current='step']")
                assert current.count() == 1
                assert current.evaluate("el => getComputedStyle(el).textDecorationLine") == "underline"
                page.keyboard.press("Escape")
                assert page.evaluate("document.activeElement.id") == "menuBtn"
                page.keyboard.press("End")
                assert page.locator("#next").is_disabled()
                assert_roles(page, [("#next", "backgroundColor", "--button-primary-bgColor-disabled")])
                page.keyboard.press("Home")
                assert page.locator(".brand-github").first.is_visible()
                assert not page.locator(".brand-azure").first.is_visible()
                assert page.locator(".theme-sun" if theme == "dark" else ".theme-moon").is_visible()
                assert not page.locator(".theme-moon" if theme == "dark" else ".theme-sun").is_visible()
                assert page.locator(".slide.active .rv").first.evaluate(
                    "el => parseFloat(getComputedStyle(el).animationDuration)") < 0.01
                if authored == "azure":
                    page.evaluate("i => deck.go(i)", ids.index("big-picture"))
                    assert page.evaluate("""() => [...document.querySelectorAll('#big-picture .stop')].every(stop => {
                      const icon = stop.querySelector('.ic').getBoundingClientRect();
                      const range = document.createRange();
                      range.selectNodeContents(stop.querySelector('h4'));
                      return [...range.getClientRects()].every(text =>
                        text.right <= icon.left || text.left >= icon.right || text.bottom <= icon.top || text.top >= icon.bottom);
                    })"""), "Primer timeline icon overlaps heading"
                    page.set_viewport_size({"width": 390, "height": 844})
                    page.evaluate("i => deck.go(i)", ids.index("ch-foundations"))
                    assert page.evaluate("""() => {
                      const numeral = document.createRange(), label = document.createRange();
                      numeral.selectNodeContents(document.querySelector('#ch-foundations .big'));
                      label.selectNodeContents(document.querySelector('#ch-foundations .eyebrow'));
                      return numeral.getBoundingClientRect().bottom <= label.getBoundingClientRect().top;
                    }"""), "Primer chapter numeral overlaps phone text"
                    page.set_viewport_size({"width": 1366, "height": 768})
                    page.evaluate("deck.go(0)")
            page.locator("#fsBtn").click()
            page.wait_for_function("document.fullscreenElement && document.getElementById('fsBtn').getAttribute('aria-pressed') === 'true'")
            assert page.locator("#fsBtn").get_attribute("aria-pressed") == "true"
            assert page.locator("#fsBtn .brand-github .fs-out").is_visible()
            assert not page.locator("#fsBtn .brand-github .fs-in").is_visible()
            page.keyboard.press("f")
            page.wait_for_function("!document.fullscreenElement && document.getElementById('fsBtn').getAttribute('aria-pressed') === 'false'")
            assert page.locator("#fsBtn").get_attribute("aria-pressed") == "false"
            page.reload()
            assert page.locator("html").get_attribute("data-theme") == "light", "query must override the saved dark theme"
            page.goto(url)
            assert page.locator("html").get_attribute("data-theme") == "dark", "saved file theme was lost"
            page.goto(url + "?theme=light")
            assert page.locator("html").get_attribute("data-brand") == authored, "brand query leaked into saved state"
        for name, story in GITHUB_EXAMPLES.items():
            html = (ROOT / "examples" / name).read_text(encoding="utf-8")
            expected_ids = re.findall(r'<section class="slide[^"]*" id="([^"]+)"', example_html(name))
            if name == "github-build-story.html":
                assert {"github-build", "github-architecture", "github-deployment", "references"} <= set(expected_ids)
            target = Path(temp) / name
            target.write_text(html.replace('data-brand="github"', 'data-brand="github" data-mode="page"', 1),
                              encoding="utf-8")
            page.set_viewport_size({"width": 1366, "height": 768})
            page.goto(target.as_uri() + "?theme=light")
            page.wait_for_function("window.deck && deck.mode() === 'page'")
            assert page.evaluate("deck.ids()") == expected_ids
            assert page.locator(".slide:visible").count() == len(expected_ids)
            assert page.locator(".slide[inert]").count() == 0
            page.set_viewport_size({"width": 390, "height": 844})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (name, "phone overflow")
            assert page.locator(".slide:visible").count() == len(expected_ids)
            page.keyboard.press("m")
            assert page.locator("#menu").is_visible()
            page.keyboard.press("Escape")
            page.goto(target.as_uri() + "?theme=dark#" + story["architecture"])
            page.wait_for_function("window.deck && deck.mode() === 'page'")
            assert page.locator("#" + story["architecture"]).is_visible()
            assert page.evaluate("window.scrollY") > 0, (name, "architecture anchor did not scroll")
        assert not external, f"Runtime network requests: {external}"
        assert not errors, errors
        browser.close()
    print("PASSED: Primer roles/states, brand/theme precedence, contrast, keyboard, fullscreen, reduced motion, offline page mode and licenses")


def assert_roles(page, checks: list[tuple[str, str, str]]) -> None:
    page.wait_for_function("""checks => checks.every(([selector, property, role]) => {
      const el = document.querySelector(selector);
      const probe = document.createElement('span');
      probe.style[property] = `var(${role})`;
      document.body.append(probe);
      const expected = getComputedStyle(probe)[property];
      probe.remove();
      return getComputedStyle(el)[property] === expected;
    })""", arg=checks, timeout=3000)


if __name__ == "__main__":
    main()
