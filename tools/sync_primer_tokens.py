#!/usr/bin/env python3
"""Embed a pinned Primer functional-token subset without adding runtime dependencies.

Normal rebuild: python tools/sync_primer_tokens.py
Offline CI:     python tools/sync_primer_tokens.py --check
Refresh source: python tools/sync_primer_tokens.py --archive <primer-primitives-11.10.0.tgz>
Obtain the archive with npm pack @primer/primitives@11.10.0 --ignore-scripts.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import tarfile
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "skills" / "html-storytelling" / "assets"
VERSION = "11.10.0"
INTEGRITY = "sha512-ihZxIst4Izry284StKFjpbYvX6R/IBFTLu+qiuAmR93PsKF2hdjoabhSYwKI8iCxOUx94jVP55bI3NoY7STjYQ=="
START, END = "/* PRIMER-TOKENS:START */", "/* PRIMER-TOKENS:END */"
SOURCES = (
    "base/size/size.css", "base/typography/typography.css",
    "functional/typography/typography.css", "functional/spacing/space.css",
    "functional/size/border.css", "functional/size/radius.css", "functional/size/size.css",
)
COMMON = """
fontStack-system fontStack-monospace text-body-weight text-body-lineHeight-large
text-body-shorthand-medium text-body-shorthand-small text-body-shorthand-large
text-title-weight-medium text-title-size-medium text-title-size-large
text-title-shorthand-medium text-title-shorthand-large
borderRadius-medium borderRadius-large borderRadius-full borderWidth-thin
focus-outline-width focus-outline-offset space-xs space-sm space-md space-lg space-xl
control-medium-size control-medium-gap control-medium-paddingInline-normal
""".split()
COLORS = """
bgColor-default bgColor-muted bgColor-emphasis bgColor-accent-muted bgColor-accent-emphasis
bgColor-attention-muted bgColor-success-muted bgColor-danger-muted bgColor-done-muted
fgColor-default fgColor-muted fgColor-accent fgColor-onEmphasis fgColor-success
fgColor-attention fgColor-danger fgColor-done fgColor-disabled
borderColor-default borderColor-muted borderColor-emphasis borderColor-accent-emphasis
borderColor-accent-muted borderColor-attention-emphasis borderColor-success-emphasis
borderColor-danger-emphasis borderColor-done-emphasis focus-outlineColor
button-default-bgColor-rest button-default-bgColor-hover button-default-bgColor-active
button-default-bgColor-disabled button-default-fgColor-rest button-default-fgColor-disabled
button-default-borderColor-rest button-default-borderColor-hover button-default-borderColor-active button-default-borderColor-disabled
button-primary-bgColor-rest button-primary-bgColor-hover button-primary-bgColor-active
button-primary-bgColor-disabled button-primary-fgColor-rest button-primary-fgColor-disabled
button-primary-borderColor-rest button-primary-borderColor-hover button-primary-borderColor-active button-primary-borderColor-disabled
""".split()
VAR = re.compile(r"var\((--[\w-]+)\)")


def declarations(css: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for key, value in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
        value = value.strip()
        if key in result and result[key] != value:
            raise ValueError(f"Conflicting source values for {key}")
        result[key] = value
    return result


def subset(tokens: dict[str, str], names: list[str]) -> dict[str, str]:
    def resolve(key: str, seen: tuple[str, ...] = ()) -> str:
        if key in seen:
            raise ValueError(f"Token cycle: {seen + (key,)}")
        value = VAR.sub(lambda match: resolve(match[1], seen + (key,)), tokens[key])
        if "var(" in value:
            raise ValueError(f"Unsupported token reference: {key}: {value}")
        return value
    return {"--" + name: resolve("--" + name) for name in sorted(names)}


def from_archive(path: Path) -> dict:
    digest = "sha512-" + base64.b64encode(hashlib.sha512(path.read_bytes()).digest()).decode()
    if digest != INTEGRITY:
        raise ValueError("Primer archive integrity differs from the pinned distribution")
    hashes = {}
    with tarfile.open(path, "r:gz") as archive:
        def read(name: str) -> str:
            member = archive.extractfile("package/" + name)
            if member is None:
                raise ValueError(f"Missing package file: {name}")
            data = member.read()
            hashes[name] = hashlib.sha256(data).hexdigest()
            return data.decode("utf-8")
        package = json.loads(read("package.json"))
        if package["name"] != "@primer/primitives" or package["version"] != VERSION:
            raise ValueError("Unexpected Primer package identity")
        if read("LICENSE").strip() != (ASSETS / "primer-primitives-LICENSE.txt").read_text(encoding="utf-8").strip():
            raise ValueError("Bundled license differs from the pinned Primer license")
        common = {}
        for source in SOURCES:
            common.update(declarations(read("dist/css/" + source)))
        themes = {}
        for theme in ("light", "dark"):
            tokens = common | declarations(read(f"dist/css/functional/themes/{theme}.css"))
            themes[theme] = subset(tokens, COLORS)
    return {"package": "@primer/primitives", "version": VERSION,
            "source": f"https://registry.npmjs.org/@primer/primitives/-/primitives-{VERSION}.tgz",
            "repository": "https://github.com/primer/primitives", "integrity": INTEGRITY,
            "source_sha256": hashes, "common": subset(common, COMMON), "themes": themes}


def css_block(data: dict) -> str:
    if data["version"] != VERSION or data["integrity"] != INTEGRITY:
        raise ValueError("Snapshot does not match the pinned Primer distribution")
    license_text = (ASSETS / "primer-primitives-LICENSE.txt").read_text(encoding="utf-8").strip()
    lines = [START, f"/* @primer/primitives {VERSION}; generated by tools/sync_primer_tokens.py.",
             "   Functional values resolved from official CSS; selectors adapted to data-theme.",
             f"   Source: {data['source']}", license_text, "*/"]
    for selector, tokens in [
        ('html[data-brand="github"]', data["common"]),
        ('html[data-brand="github"][data-theme="light"]', data["themes"]["light"]),
        ('html[data-brand="github"][data-theme="dark"]', data["themes"]["dark"]),
    ]:
        lines += [selector + " {", *(f"  {key}: {value};" for key, value in sorted(tokens.items())), "}"]
    return "\n".join(lines + [END])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--archive", type=Path)
    args = parser.parse_args()
    snapshot = ASSETS / "primer-primitives.json"
    data = from_archive(args.archive) if args.archive else json.loads(snapshot.read_text(encoding="utf-8"))
    block = css_block(data)
    template = ASSETS / "deck-template.html"
    html = template.read_text(encoding="utf-8")
    if html.count(START) != 1 or html.count(END) != 1:
        raise ValueError("Template requires exactly one Primer token block")
    before, remainder = html.split(START)
    current, after = remainder.split(END)
    if args.check:
        if START + current + END != block:
            raise SystemExit("Primer token block is out of date: run python tools/sync_primer_tokens.py")
        print(f"Primer {VERSION}: snapshot and embedded tokens agree")
        return
    if args.archive:
        with snapshot.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(data, indent=2) + "\n")
    with template.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(before + block + after)
    print(f"Embedded Primer {VERSION} functional tokens")


if __name__ == "__main__":
    main()
