#!/usr/bin/env python3
"""Offline checks for this repository. Run before every commit; CI runs it on each push.

1. Each skills/<name>/SKILL.md has valid frontmatter (name = folder, description <= 1024 chars)
   and stays within 500 lines.
2. Every relative Markdown link and #anchor resolves.
3. Every Python script compiles and every JSON file parses; plugin manifests agree.
4. examples/sample-deck.html matches the current template (outside the icon sprite) and
   passes the skill's static gate (check_deck.py) with 0 errors.

Usage: python tools/validate_skill.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXAMPLE = ROOT / "examples" / "sample-deck.html"
problems: list[str] = []


def err(msg: str) -> None:
    problems.append(msg)
    print(f"ERROR {msg}")


def ok(msg: str) -> None:
    print(f"ok    {msg}")


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def strip_code(md: str) -> str:
    return re.sub(r"```.*?```", "", md, flags=re.S)


def slug(heading: str) -> str:
    s = re.sub(r"`([^`]*)`", r"\1", heading.strip().lower())
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(md: str) -> set[str]:
    return {slug(h) for h in re.findall(r"^#{1,6}\s+(.+)$", strip_code(md), re.M)}


def check_links(md_path: Path) -> int:
    text = strip_code(read(md_path))
    count = 0
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", link) or link.startswith("<"):
            continue  # external URL (https:, file:, mailto:) or placeholder
        count += 1
        path, _, frag = link.partition("#")
        target = md_path if not path else (md_path.parent / path).resolve()
        rel = md_path.relative_to(ROOT).as_posix()
        if not target.exists():
            err(f"{rel}: broken link ({link})")
        elif frag and target.suffix == ".md" and frag not in anchors(read(target)):
            err(f"{rel}: missing anchor ({link})")
    return count


def frontmatter(skill_md: Path) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", read(skill_md), re.S)
    if not m:
        return {}
    lines, data, i = m.group(1).split("\n"), {}, 0
    while i < len(lines):
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", lines[i])
        if km:
            key, val = km.group(1), km.group(2).strip()
            if val in (">", ">-", "|", "|-"):
                block = []
                while i + 1 < len(lines) and (lines[i + 1].startswith((" ", "\t")) or not lines[i + 1].strip()):
                    i += 1
                    block.append(lines[i].strip())
                val = " ".join(b for b in block if b)
            data[key] = val.strip("'\"")
        i += 1
    return data


def check_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    name = skill_dir.name
    if not skill_md.exists():
        err(f"skills/{name}: SKILL.md missing")
        return
    fm = frontmatter(skill_md)
    if fm.get("name") != name:
        err(f"skills/{name}: frontmatter name '{fm.get('name')}' must equal the folder name")
    desc = fm.get("description", "")
    if not desc:
        err(f"skills/{name}: description missing")
    elif len(desc) > 1024:
        err(f"skills/{name}: description is {len(desc)} characters (max 1024)")
    lines = read(skill_md).count("\n") + 1
    if lines > 500:
        err(f"skills/{name}: SKILL.md has {lines} lines (max 500)")
    ok(f"skills/{name}: frontmatter ({len(desc)}-char description), {lines} lines")


def check_python_and_json() -> None:
    for py in sorted(ROOT.rglob("*.py")):
        if ".git" in py.parts:
            continue
        try:
            compile(read(py), str(py), "exec")
        except SyntaxError as exc:
            err(f"{py.relative_to(ROOT).as_posix()}: does not compile (line {exc.lineno}: {exc.msg})")
    for js in sorted(ROOT.rglob("*.json")):
        if ".git" in js.parts:
            continue
        try:
            json.loads(read(js))
        except json.JSONDecodeError as exc:
            err(f"{js.relative_to(ROOT).as_posix()}: invalid JSON ({exc})")
    ok("Python scripts compile and JSON files parse")


def check_manifests() -> None:
    manifests = [ROOT / "plugin.json", ROOT / ".claude-plugin" / "plugin.json"]
    seen = set()
    for m in manifests:
        if not m.exists():
            err(f"{m.relative_to(ROOT).as_posix()} missing")
            continue
        d = json.loads(read(m))
        seen.add((d.get("name"), d.get("version")))
        for s in d.get("skills", []) if isinstance(d.get("skills"), list) else [d.get("skills")]:
            if s and not (ROOT / s).exists():
                err(f"{m.relative_to(ROOT).as_posix()}: skills path {s} does not exist")
    market = ROOT / ".claude-plugin" / "marketplace.json"
    if market.exists():
        for p in json.loads(read(market)).get("plugins", []):
            seen.add((p.get("name"), p.get("version")))
    if len(seen) != 1:
        err(f"plugin manifests disagree on name/version: {sorted(seen)}")
    else:
        ok(f"plugin manifests agree: {seen.pop()}")


def variable_parts_removed(html: str) -> str:
    html = re.sub(r"<!-- ICON-SPRITE:START -->.*?<!-- ICON-SPRITE:END -->", "", html, flags=re.S)
    html = re.sub(r"<title>.*?</title>", "", html, flags=re.S)
    return re.sub(r'<meta name="description"[^>]*>', "", html)


def check_example() -> None:
    template = SKILLS / "html-storytelling" / "assets" / "deck-template.html"
    if not EXAMPLE.exists():
        err("examples/sample-deck.html missing: run python tools/build_example.py")
        return
    if variable_parts_removed(read(template)) != variable_parts_removed(read(EXAMPLE)):
        err("examples/sample-deck.html is out of date with the template: run python tools/build_example.py")
    checker = SKILLS / "html-storytelling" / "scripts" / "check_deck.py"
    res = subprocess.run([sys.executable, str(checker), str(EXAMPLE)], capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if res.returncode != 0:
        err("examples/sample-deck.html fails check_deck.py:\n" + res.stdout[-3000:])
    else:
        ok("examples/sample-deck.html matches the template and passes check_deck.py")


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    skill_dirs = sorted(d for d in SKILLS.iterdir() if d.is_dir())
    if not skill_dirs:
        err("no skills found under skills/")
    for d in skill_dirs:
        check_skill(d)
    md_files = [ROOT / "README.md", ROOT / "CHANGELOG.md"]
    for d in skill_dirs:
        md_files += [d / "SKILL.md", d / "README.md", *sorted((d / "references").glob("*.md"))]
    links = sum(check_links(p) for p in md_files if p.exists())
    ok(f"{links} relative links checked in {len(md_files)} Markdown files")
    check_python_and_json()
    check_manifests()
    check_example()
    print(f"\n{'FAILED' if problems else 'PASSED'}: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
