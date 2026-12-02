#!/usr/bin/env python3
"""Offline checks for this repository. Run before every commit; CI runs it on each push.

1. Each skills/<name>/SKILL.md has valid frontmatter (name = folder, description <= 1024 chars)
   and stays within 500 lines.
2. Every relative Markdown link and #anchor resolves.
3. Every Python script compiles and every JSON file parses; plugin manifests agree.
4. All examples match their current sources and pass the static gate.
5. Primer snapshot/provenance, embedded license, functional roles and DESIGN.md agree.
6. The deck-intent lint in check_deck.py flags banned framing and accepts clean decks.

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


def sprite_removed(html: str) -> str:
    return re.sub(r"<!-- ICON-SPRITE:START -->.*?<!-- ICON-SPRITE:END -->", "", html, flags=re.S)


def check_example() -> None:
    from build_example import EXAMPLES, example_html
    checker = SKILLS / "html-storytelling" / "scripts" / "check_deck.py"
    for name in EXAMPLES:
        example = ROOT / "examples" / name
        if not example.exists():
            err(f"examples/{name} missing: run python tools/build_example.py")
            continue
        if sprite_removed(read(example)) != sprite_removed(example_html(name)):
            err(f"examples/{name} is out of date: run python tools/build_example.py")
        res = subprocess.run([sys.executable, str(checker), str(example)], capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
        if res.returncode != 0:
            err(f"examples/{name} fails check_deck.py:\n" + res.stdout[-3000:] + res.stderr[-1000:])
        else:
            ok(f"examples/{name} passes check_deck.py")


def check_primer() -> None:
    from sync_primer_tokens import ASSETS, COLORS, COMMON, END, INTEGRITY, START, VERSION, css_block
    data = json.loads(read(ASSETS / "primer-primitives.json"))
    if data.get("package") != "@primer/primitives" or data.get("version") != VERSION or data.get("integrity") != INTEGRITY:
        err("Primer source identity/integrity differs from the pinned distribution")
        return
    expected_source = f"https://registry.npmjs.org/@primer/primitives/-/primitives-{VERSION}.tgz"
    if data.get("source") != expected_source or data.get("repository") != "https://github.com/primer/primitives":
        err("Primer source URLs must identify the pinned official package")
    if not data.get("source_sha256") or any(not re.fullmatch(r"[a-f0-9]{64}", digest) for digest in data["source_sha256"].values()):
        err("Primer source-file checksums missing or malformed")
    for label, tokens, names in [
        ("common", data["common"], COMMON),
        ("light", data["themes"]["light"], COLORS),
        ("dark", data["themes"]["dark"], COLORS),
    ]:
        if set(tokens) != {"--" + name for name in names} or any("var(" in value for value in tokens.values()):
            err(f"Primer {label} snapshot has missing, extra or unresolved tokens")
    template = read(ASSETS / "deck-template.html")
    if template.count(START) != 1 or template.count(END) != 1 or css_block(data) not in template:
        err("Embedded Primer CSS differs from snapshot: run python tools/sync_primer_tokens.py")
    adapter = template.split("/* GitHub export adapters:", 1)[-1].split("/* 10", 1)[0]
    if set(re.findall(r"#[a-fA-F0-9]{3,8}\b", adapter)) - {"#0fbf3e"}:
        err("GitHub adapter defines raw colors instead of Primer semantic roles")
    if re.search(r"var\(--(?:base-|color-scale-)", adapter):
        err("GitHub adapter directly consumes a base token")
    defined = set(data["common"]) | set(data["themes"]["light"])
    defined |= set(re.findall(r"(--[\w-]+)\s*:", template))
    missing = set(re.findall(r"var\((--[\w-]+)", adapter)) - defined
    if missing:
        err(f"GitHub adapter has unresolved roles: {sorted(missing)}")
    design = read(ASSETS / "github-DESIGN.md")
    if not re.match(r'^---\nversion: "[^"]+"\nname: "[^"]+"', design) or any(
        required not in design for required in ("colors:", "typography:", "components:", "Primer React", "ThemeProvider", "offline")
    ):
        err("GitHub DESIGN.md is missing its machine-readable contract or React/offline boundary")
    from check_brand_profiles import check_icons
    check_icons()
    ok("Primer token source, embedding, adapter roles, DESIGN.md and icon notices checked")


INTENT_FIXTURE = """<!doctype html><html lang="en" data-intent="{intent}"><head><title>Fixture</title></head><body>
<section class="slide" id="day" data-title="A day reimagined" data-chapter="Story" data-nosource>
<h2>Her shift starts with a prepared brief</h2><p><span class="tag">Concept</span> {text}</p></section>
</body></html>"""


def check_intent_lint() -> None:
    import tempfile
    checker = SKILLS / "html-storytelling" / "scripts" / "check_deck.py"
    cases = [  # (intent, visible text, expected substring in output or None for a clean run)
        ("innovation", "Agents prepare the plan before she arrives.", None),
        ("innovation", "The ask: approve a pilot. Honest assessment of blockers.", "innovation intent bans this framing"),
        ("innovation pitch", "Next steps and our ask.", "innovation intent bans this framing"),
        ("industry", "A leading bank saw fewer handoffs.", "industry intent bans this framing"),
        ("discovery", "Our recommendation is to start now.", "discovery intent bans this framing"),
        ("pitch", "Outcomes in one view.", "no slide whose id or title names the ask"),
        ("unknown", "Text.", 'unknown intent "unknown"'),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        for n, (intent, text, expect) in enumerate(cases):
            deck = Path(tmp) / f"intent-{n}.html"
            deck.write_text(INTENT_FIXTURE.format(intent=intent, text=text), encoding="utf-8")
            res = subprocess.run([sys.executable, str(checker), str(deck)], capture_output=True, text=True,
                                 encoding="utf-8", errors="replace")
            if expect is None and ("intent bans" in res.stdout or "[intent]" in res.stdout):
                err(f"intent lint flagged a clean {intent} fixture:\n{res.stdout[-1500:]}")
            elif expect is not None and expect not in res.stdout:
                err(f"intent lint missed '{expect}' for {intent}:\n{res.stdout[-1500:]}")
    ok(f"deck-intent lint behaves on {len(cases)} fixtures")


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
    md_files += sorted((ROOT / "docs").rglob("*.md"))
    for d in skill_dirs:
        md_files += [d / "SKILL.md", d / "README.md", *sorted((d / "references").glob("*.md")),
                     *sorted((d / "assets").glob("*.md"))]
    links = sum(check_links(p) for p in md_files if p.exists())
    ok(f"{links} relative links checked in {len(md_files)} Markdown files")
    check_python_and_json()
    check_manifests()
    check_primer()
    check_intent_lint()
    check_example()
    print(f"\n{'FAILED' if problems else 'PASSED'}: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
