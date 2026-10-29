#!/usr/bin/env python3
"""Rebuild examples/sample-deck.html from the skill template with official icons.

Run after changing assets/deck-template.html or assets/icon-map.default.json.
The first run downloads the official icon packs (cached afterwards).

Usage: python tools/build_example.py
"""
from __future__ import annotations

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


def main() -> int:
    html = (SKILL / "assets" / "deck-template.html").read_text(encoding="utf-8")
    for old, new in (TITLE, DESCRIPTION):
        if old not in html:
            print(f"Template text not found, update tools/build_example.py: {old}")
            return 1
        html = html.replace(old, new)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    cmd = [sys.executable, str(SKILL / "scripts" / "build_icon_sprite.py"), "build",
           "--map", str(SKILL / "assets" / "icon-map.default.json"), "--inject", str(OUT), "--prune"]
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Rebuilt {OUT.relative_to(ROOT).as_posix()}")
    return res.returncode


if __name__ == "__main__":
    sys.exit(main())
