#!/usr/bin/env python3
"""Rebuild the Azure and GitHub stories from the shared template with official icons.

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
OUT = ROOT / "examples"
GITHUB_EXAMPLES = {
    "github-build-story.html": {
        "slides": "github-slides.html", "title": "GitHub delivery story",
        "heading": "Delivery story", "icon": "gh-repo",
        "description": "GitHub delivery architecture, review and deployment trust.",
        "architecture": "github-architecture",
    },
    "github-runners-story.html": {
        "slides": "github-runners-slides.html", "title": "GitHub runner-hosting story",
        "heading": "Runner hosting", "icon": "gh-runner",
        "description": "GitHub-hosted and self-hosted runner architectures and operating trade-offs.",
        "architecture": "self-hosted-runner-architecture",
    },
    "github-governance-story.html": {
        "slides": "github-governance-slides.html", "title": "GitHub enterprise-governance story",
        "heading": "Enterprise governance", "icon": "gh-org",
        "description": "GitHub Enterprise Cloud ownership, identity, policy and audit architecture.",
        "architecture": "governance-architecture",
    },
}
EXAMPLES = ("sample-deck.html", *GITHUB_EXAMPLES)

TITLE = ("<title>Contoso · Governed AI agents on Azure | Briefing</title>",
         "<title>Sample deck · html-storytelling (Azure Daylight)</title>")
DESCRIPTION = ('content="Replace with one sentence describing this deck for its audience."',
               'content="Sample deck showing every slide pattern of the html-storytelling skill, built with official Microsoft icons."')


def example_html(name: str) -> str:
    if name not in EXAMPLES:
        raise ValueError(f"Unknown example: {name}")
    html = (SKILL / "assets" / "deck-template.html").read_text(encoding="utf-8")
    for old, new in (TITLE, DESCRIPTION):
        if old not in html:
            raise ValueError(f"Template text not found, update tools/build_example.py: {old}")
        html = html.replace(old, new)
    if name in GITHUB_EXAMPLES:
        story = GITHUB_EXAMPLES[name]
        html = html.replace('data-brand="azure"', 'data-brand="github"', 1)
        html = re.sub(r"<title>.*?</title>", f"<title>{story['title']} · html-storytelling</title>", html, count=1)
        html = html.replace(DESCRIPTION[1], f'content="{story["description"]} Sources verified 13 November 2026."')
        html = html.replace('<div class="brand"><svg aria-hidden="true"><use href="#az-foundry"/></svg>Contoso briefing <small>· Governed AI agents on Azure</small></div>',
                            f'<div class="brand"><svg aria-hidden="true"><use href="#{story["icon"]}"/></svg>{story["heading"]} <small>· GitHub architecture example</small></div>', 1)
        start, end = "<!-- SLIDES:START -->", "<!-- SLIDES:END -->"
        before, rest = html.split(start, 1)
        _, after = rest.split(end, 1)
        slides = (SKILL / "assets" / story["slides"]).read_text(encoding="utf-8")
        html = before + start + "\n" + slides + "\n" + end + after
    return html


def main() -> int:
    for name in EXAMPLES:
        out = OUT / name
        html = example_html(name)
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
