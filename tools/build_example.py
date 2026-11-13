#!/usr/bin/env python3
"""Rebuild the Azure and GitHub examples from the shared template with official icons.

Run after changing the template, GitHub slide starter or default icon map.
The first run downloads the official icon packs (cached afterwards).

Usage: python tools/build_example.py
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "html-storytelling"
OUT = ROOT / "examples" / "sample-deck.html"

TITLE = ("<title>Contoso · Governed AI agents on Azure | Briefing</title>",
         "<title>Sample deck · html-storytelling (Azure Daylight)</title>")
DESCRIPTION = ('content="Replace with one sentence describing this deck for its audience."',
               'content="Sample deck showing every slide pattern of the html-storytelling skill, built with official Microsoft icons."')


def example_html(brand: str) -> str:
    html = (SKILL / "assets" / "deck-template.html").read_text(encoding="utf-8")
    for old, new in (TITLE, DESCRIPTION):
        if old not in html:
            raise ValueError(f"Template text not found, update tools/build_example.py: {old}")
        html = html.replace(old, new)
    if brand == "github":
        html = html.replace('data-brand="azure"', 'data-brand="github"', 1)
        html = re.sub(r"<title>.*?</title>", "<title>GitHub build story · html-storytelling</title>", html, count=1)
        html = html.replace(DESCRIPTION[1], 'content="GitHub-themed build storytelling and architecture example. Sources verified 8 November 2026."')
        html = html.replace('<div class="brand"><svg aria-hidden="true"><use href="#az-foundry"/></svg>Contoso briefing <small>· Governed AI agents on Azure</small></div>',
                            '<div class="brand"><svg aria-hidden="true"><use href="#gh-repo"/></svg>Build story <small>· GitHub architecture example</small></div>', 1)
        start, end = "<!-- SLIDES:START -->", "<!-- SLIDES:END -->"
        before, rest = html.split(start, 1)
        _, after = rest.split(end, 1)
        slides = (SKILL / "assets" / "github-slides.html").read_text(encoding="utf-8")
        html = before + start + "\n" + slides + "\n" + end + after
    elif brand != "azure":
        raise ValueError(f"Unknown brand: {brand}")
    return html


def main() -> int:
    for brand, out in (("azure", OUT), ("github", OUT.with_name("github-build-story.html"))):
        html = example_html(brand)
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        cmd = [sys.executable, str(SKILL / "scripts" / "build_icon_sprite.py"), "build",
               "--map", str(SKILL / "assets" / "icon-map.default.json"), "--inject", str(out), "--prune"]
        res = subprocess.run(cmd)
        if res.returncode != 0:
            return res.returncode
        print(f"Rebuilt {out.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
