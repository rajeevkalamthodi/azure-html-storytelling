#!/usr/bin/env python3
"""Build an inline <symbol> sprite from OFFICIAL Microsoft icon packages.

Why: decks must use official product icons (never redrawn or emoji), stay a single
offline HTML file, and survive many icons on one page. Official SVGs reuse
gradient IDs, so each icon is sanitized and its IDs are prefixed before inlining.

Packs (downloaded on first use from the official pages, then cached):
  azure          Azure architecture icons   learn.microsoft.com/azure/architecture/icons
  entra          Microsoft Entra icons       learn.microsoft.com/entra/architecture/architecture-icons
  powerplatform  Power Platform + Copilot Studio + Agent 365 icons
                 learn.microsoft.com/power-platform/guidance/icons
  fabric         Microsoft Fabric icons      learn.microsoft.com/fabric/fundamentals/icons
  fluent         Fluent UI System Icons (MIT) for generic glyphs (person, shield, doc...)
  octicon        GitHub Octicons (MIT), e.g. mark-github

Spec syntax (value side of the map):
  azure:Key Vaults                       name search inside the pack (exact name wins)
  azure:security/10245-icon-service-Key-Vaults.svg   exact path suffix inside the zip
  fluent:shield_checkmark:24:regular     fluent:<snake_name>:<size>:<regular|filled|color>
  octicon:mark-github:24                 octicon:<name>:<16|24>

Commands:
  fetch   [--packs azure,entra,...] [--force]
  search  TERM [TERM...] [--packs ...] [--limit N]
  build   (--map FILE.json | --icon ID=SPEC ...) [--out sprite.html] [--inject deck.html]
          [--replace] [--prune] [--zip pack=PATH ...]
  list    --inject deck.html        show symbols currently inside a deck
  gallery deck.html --out icons.html   visual contact sheet to eyeball every icon + its source

Examples:
  python build_icon_sprite.py search "front door" "key vault" "copilot studio"
  python build_icon_sprite.py build --map ../assets/icon-map.default.json --inject deck.html --prune
  python build_icon_sprite.py build --icon az-kv="azure:Key Vaults" --icon f-lock=fluent:lock_closed:24:regular --inject deck.html
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

UA = "Mozilla/5.0 (html-storytelling icon builder)"
START = "<!-- ICON-SPRITE:START -->"
END = "<!-- ICON-SPRITE:END -->"
SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"

PACKS = {
    "azure": {
        "page": "https://learn.microsoft.com/en-us/azure/architecture/icons/",
        "pattern": r"https://arch-center\.azureedge\.net/icons/Azure_Public_Service_Icons_V(\d+)\.zip",
        "fallback": "https://arch-center.azureedge.net/icons/Azure_Public_Service_Icons_V24.zip",
        "terms": "Microsoft permits use in architectural diagrams, training materials, or documentation.",
    },
    "entra": {
        "page": "https://learn.microsoft.com/en-us/entra/architecture/architecture-icons",
        "pattern": r"https://download\.microsoft\.com/[^\"')\s]+?\.zip",
        "fallback": "https://download.microsoft.com/download/3/1/a/31a56038-856a-4489-88e4-ee5a1c4352be/Microsoft%20Entra%20architecture%20icons%20-%20Oct%202023.zip",
        "terms": "Microsoft permits use in architectural diagrams, training materials, or documentation.",
    },
    "powerplatform": {
        "page": "https://learn.microsoft.com/en-us/power-platform/guidance/icons",
        "pattern": r"https://download\.microsoft\.com/[^\"')\s]+?\.zip",
        "fallback": "https://download.microsoft.com/download/498606aa-6d27-4f13-aa5c-1401078c153b/Power-Platform-icons-scalable.zip",
        "terms": "Microsoft permits use in architectural diagrams, training materials, or documentation.",
    },
    "fabric": {
        "page": None,
        "pattern": None,
        "fallback": "https://raw.githubusercontent.com/microsoft/fabric-samples/main/docs-samples/Icons.zip",
        "terms": "Microsoft permits use in architectural diagrams, training materials, slide decks or documentation.",
    },
}
ZIP_PACKS = tuple(PACKS)
FLUENT_RAW = "https://raw.githubusercontent.com/microsoft/fluentui-system-icons/main/assets/{folder}/SVG/ic_fluent_{name}_{size}_{style}.svg"
OCTICON_RAW = "https://raw.githubusercontent.com/primer/octicons/main/icons/{name}-{size}.svg"


# ----------------------------------------------------------------------------- cache / download
def cache_dir() -> Path:
    env = os.environ.get("HTML_STORYTELLING_CACHE")
    if env:
        base = Path(env)
    elif os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        base = Path(os.environ["LOCALAPPDATA"]) / "html-storytelling" / "icon-cache"
    else:
        base = Path.home() / ".cache" / "html-storytelling" / "icon-cache"
    base.mkdir(parents=True, exist_ok=True)
    return base


def http_get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310 - official Microsoft/GitHub URLs only
        return r.read()


def discover_zip_url(pack: str) -> str:
    spec = PACKS[pack]
    if not spec["page"]:
        return spec["fallback"]
    try:
        html = http_get(spec["page"], timeout=30).decode("utf-8", "replace")
        hits = re.findall(spec["pattern"], html)
        if pack == "azure" and hits:
            best = max(int(v) for v in hits)
            return f"https://arch-center.azureedge.net/icons/Azure_Public_Service_Icons_V{best}.zip"
        full = re.findall(spec["pattern"].replace("(\\d+)", "\\d+"), html) if pack != "azure" else []
        if full:
            return full[0]
    except Exception as exc:  # network or parsing problem: fall back to the last verified URL
        print(f"  ! could not read {spec['page']} ({exc}); using fallback URL", file=sys.stderr)
    return spec["fallback"]


def pack_zip(pack: str, overrides: dict[str, str], force: bool = False) -> Path:
    if pack in overrides:
        p = Path(overrides[pack]).expanduser()
        if not p.is_file():
            sys.exit(f"--zip {pack}={p} does not exist")
        return p
    target = cache_dir() / f"{pack}.zip"
    meta = cache_dir() / f"{pack}.source.txt"
    if target.is_file() and not force:
        return target
    url = discover_zip_url(pack)
    print(f"  downloading {pack} icons: {url}", file=sys.stderr)
    data = http_get(url, timeout=180)
    target.write_bytes(data)
    meta.write_text(url + "\n" + PACKS[pack]["terms"] + "\n", encoding="utf-8")
    return target


def pack_source(pack: str) -> str:
    meta = cache_dir() / f"{pack}.source.txt"
    return meta.read_text(encoding="utf-8").splitlines()[0] if meta.is_file() else pack


def fetch_cached(url: str, name: str) -> bytes:
    p = cache_dir() / "raw" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.is_file():
        return p.read_bytes()
    data = http_get(url, timeout=60)
    p.write_bytes(data)
    return data


# ----------------------------------------------------------------------------- search inside packs
def norm(s: str) -> str:
    s = Path(s).stem
    s = re.sub(r"^\d+[-_ ]*", "", s)
    s = re.sub(r"(?i)^icon[-_ ]service[-_ ]", "", s)
    s = re.sub(r"(?i)^(ic[-_ ]fluent[-_ ])", "", s)
    s = s.replace("&", " and ")
    s = re.sub(r"[-_()\[\],.+]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def zip_svgs(zpath: Path) -> list[str]:
    with zipfile.ZipFile(zpath) as z:
        names = [n for n in z.namelist() if n.lower().endswith(".svg") and "__macosx" not in n.lower()]
    seen, out = set(), []
    for n in sorted(names, key=lambda x: (len(x), x)):
        key = Path(n).name.lower()
        if key in seen:  # identical icon filed under several categories
            continue
        seen.add(key)
        out.append(n)
    return out


def resolve_in_pack(names: list[str], term: str) -> tuple[str | None, list[str]]:
    t = term.strip().replace("\\", "/")
    if t.lower().endswith(".svg"):
        hits = [n for n in names if n.lower().endswith(t.lower()) or Path(n).name.lower() == Path(t).name.lower()]
        return (hits[0] if hits else None), hits[1:]
    nt = norm(t)
    exact = [n for n in names if norm(n) == nt]
    if exact:
        return exact[0], exact[1:]
    words = nt.split()
    cands = [n for n in names if all(w in norm(n).split() or w in norm(n) for w in words)]
    cands.sort(key=lambda n: (not norm(n).startswith(nt), len(norm(n)), n))
    return (cands[0] if cands else None), cands[1:]


# ----------------------------------------------------------------------------- sanitize -> <symbol>
DROP_TAGS = {"script", "foreignObject", "title", "desc", "metadata", "style", "a"}
CARRY_ATTRS = {"fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin", "fill-rule",
               "clip-rule", "opacity", "fill-opacity", "stroke-opacity", "color", "style"}


def local(name: str) -> str:
    return name.split("}", 1)[1] if name.startswith("{") else name


def ns_of(name: str) -> str:
    return name[1:].split("}", 1)[0] if name.startswith("{") else ""


def parse_css_classes(css: str) -> dict[str, str]:
    rules: dict[str, str] = {}
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        for s in sel.split(","):
            s = s.strip()
            if re.fullmatch(r"\.[\w-]+", s):
                rules[s[1:]] = (rules.get(s[1:], "") + ";" + body.strip()).strip(";")
    return rules


def esc_attr(v: str) -> str:
    return v.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def esc_text(v: str) -> str:
    return v.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def serialize(el: ET.Element) -> str:
    tag = local(el.tag)
    attrs = "".join(f' {k}="{esc_attr(v)}"' for k, v in el.attrib.items())
    inner = esc_text(el.text) if el.text and el.text.strip() else ""
    for ch in el:
        inner += serialize(ch)
        if ch.tail and ch.tail.strip():
            inner += esc_text(ch.tail)
    return f"<{tag}{attrs}>{inner}</{tag}>" if inner else f"<{tag}{attrs}/>"


def to_symbol(svg_bytes: bytes, sym_id: str, source: str, recolor: str | None = None,
              currentcolor_wrap: bool = False) -> str:
    text = svg_bytes.decode("utf-8-sig", "replace")
    text = re.sub(r"<\?xml[^>]*\?>", "", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<!DOCTYPE[^>\[]*>", "", text)
    root = ET.fromstring(text)
    if local(root.tag) != "svg":
        raise ValueError("not an <svg> root")

    classes: dict[str, str] = {}
    for st in root.iter():
        if local(st.tag) == "style" and st.text:
            classes.update(parse_css_classes(st.text))

    def clean(el: ET.Element) -> None:
        for ch in list(el):
            if local(ch.tag) in DROP_TAGS and local(ch.tag) != "a" or (ns_of(ch.tag) not in ("", SVG_NS)):
                el.remove(ch)
                continue
            if local(ch.tag) == "a":  # unwrap links: keep artwork, drop navigation
                ch.tag = f"{{{SVG_NS}}}g"
            clean(ch)
        new = {}
        for k, v in el.attrib.items():
            ln, ns = local(k), ns_of(k)
            if ln.lower().startswith("on") or ln in ("data-name",):
                continue
            if ns == XLINK_NS and ln == "href":
                ln = "href"
            elif ns not in ("",):
                continue
            if ln == "href" and not v.startswith("#"):
                continue
            new[ln] = v
        cls = new.pop("class", None)
        if cls and classes:
            decl = ";".join(classes[c] for c in cls.split() if c in classes)
            if decl:
                new["style"] = (decl + ";" + new.get("style", "")).strip(";")
        el.attrib.clear()
        el.attrib.update(new)

    clean(root)

    # prefix every id and its references so icons never collide on one page
    ids = [el.get("id") for el in root.iter() if el.get("id")]
    mapping = {old: f"{sym_id}-{re.sub(r'[^A-Za-z0-9_-]', '_', old)}" for old in ids}
    for el in root.iter():
        for k, v in list(el.attrib.items()):
            if k == "id" and v in mapping:
                el.set(k, mapping[v])
            elif k == "href" and v.startswith("#") and v[1:] in mapping:
                el.set(k, "#" + mapping[v[1:]])
            elif "url(#" in v:
                el.set(k, re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{mapping.get(m.group(1), m.group(1))})", v))

    if recolor:  # monochrome Fluent glyphs follow the surrounding text colour
        for el in root.iter():
            for k in ("fill", "stroke"):
                v = el.get(k)
                if v and v.lower() in (recolor.lower(), "#212121", "#242424", "black", "#000", "#000000"):
                    el.set(k, "currentColor")

    vb = root.get("viewBox")
    if not vb:
        w = re.sub(r"[^\d.]", "", root.get("width", "24")) or "24"
        h = re.sub(r"[^\d.]", "", root.get("height", "24")) or "24"
        vb = f"0 0 {w} {h}"
    carry = {k: v for k, v in root.attrib.items() if k in CARRY_ATTRS}
    if currentcolor_wrap and "fill" not in carry:
        carry["fill"] = "currentColor"
    body = "".join(serialize(ch) for ch in root)
    if carry:
        attrs = "".join(f' {k}="{esc_attr(v)}"' for k, v in carry.items())
        body = f"<g{attrs}>{body}</g>"
    return f'<symbol id="{sym_id}" viewBox="{esc_attr(vb)}" data-src="{esc_attr(source)}">{body}</symbol>'


# ----------------------------------------------------------------------------- spec resolution
def resolve_spec(sym_id: str, spec: str, overrides: dict[str, str], zip_cache: dict) -> str:
    pack, _, rest = spec.partition(":")
    pack = pack.strip().lower()
    if pack in ZIP_PACKS:
        if pack not in zip_cache:
            zp = pack_zip(pack, overrides)
            zip_cache[pack] = (zp, zip_svgs(zp))
        zp, names = zip_cache[pack]
        hit, alts = resolve_in_pack(names, rest)
        if not hit:
            raise LookupError(f"{sym_id}: no '{rest}' in {pack} pack - run: search \"{rest}\" --packs {pack}")
        if alts:
            print(f"  ~ {sym_id}: chose {Path(hit).name}; alternatives: "
                  + ", ".join(Path(a).name for a in alts[:4]), file=sys.stderr)
        with zipfile.ZipFile(zp) as z:
            data = z.read(hit)
        src = f"{pack}:{'/'.join(hit.split('/')[-2:])}"
        return to_symbol(data, sym_id, src)
    if pack == "fluent":
        parts = rest.split(":")
        name = parts[0].strip().lower().replace(" ", "_").replace("-", "_")
        size = parts[1] if len(parts) > 1 and parts[1] else "24"
        style = parts[2] if len(parts) > 2 and parts[2] else "regular"
        words = name.split("_")
        folders = [" ".join(w.capitalize() for w in words), " ".join([words[0].capitalize()] + words[1:])]
        last = None
        for folder in dict.fromkeys(folders):
            url = FLUENT_RAW.format(folder=urllib.parse.quote(folder), name=name, size=size, style=style)
            try:
                data = fetch_cached(url, f"fluent_{name}_{size}_{style}.svg")
                return to_symbol(data, sym_id, f"fluent:{name}:{size}:{style}",
                                 recolor="#212121" if style in ("regular", "filled") else None)
            except Exception as exc:  # try the next folder spelling
                last = exc
        raise LookupError(f"{sym_id}: Fluent icon '{name}' {size} {style} not found ({last}). "
                          "Browse https://github.com/microsoft/fluentui-system-icons/blob/main/icons_regular.md")
    if pack == "octicon":
        parts = rest.split(":")
        name, size = parts[0].strip(), (parts[1] if len(parts) > 1 else "24")
        url = OCTICON_RAW.format(name=name, size=size)
        data = fetch_cached(url, f"octicon_{name}_{size}.svg")
        return to_symbol(data, sym_id, url, currentcolor_wrap=True)
    if pack == "file":
        p = Path(rest).expanduser()
        return to_symbol(p.read_bytes(), sym_id, f"file:{p.name}")
    raise ValueError(f"{sym_id}: unknown pack '{pack}' in spec '{spec}'")


# ----------------------------------------------------------------------------- deck injection
SYMBOL_RE = re.compile(r"<symbol\b[^>]*\bid=\"([^\"]+)\"[^>]*>.*?</symbol>", re.S)


def write_lf(path: str | Path, text: str) -> None:
    """Write UTF-8 with LF line endings on every OS, so rebuilt decks diff cleanly."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def sprite_html(symbols: dict[str, str]) -> str:
    body = "\n".join(symbols[k] for k in sorted(symbols))
    notice = ""
    if 'data-src="octicon:' in body or "https://raw.githubusercontent.com/primer/octicons/" in body:
        license_text = (Path(__file__).resolve().parents[1] / "assets" / "octicons-LICENSE.txt").read_text(encoding="utf-8")
        notice = "<!-- Octicons: https://github.com/primer/octicons\n" + license_text + "\n-->\n"
    return (f"{START}\n{notice}<svg xmlns=\"http://www.w3.org/2000/svg\" class=\"icon-sprite\" aria-hidden=\"true\" "
            f"focusable=\"false\" style=\"position:absolute;width:0;height:0;overflow:hidden\"><defs>\n"
            f"{body}\n</defs></svg>\n{END}")


def split_deck(html: str) -> tuple[str, str, str]:
    a, b = html.find(START), html.find(END)
    if a < 0 or b < 0 or b < a:
        sys.exit(f"Deck has no {START} ... {END} markers. Start from assets/deck-template.html.")
    return html[:a], html[a:b + len(END)], html[b + len(END):]


def referenced_ids(html_outside_sprite: str) -> set[str]:
    refs = set(re.findall(r"href=\"#([^\"]+)\"", html_outside_sprite))
    refs |= set(re.findall(r"url\(#([^)]+)\)", html_outside_sprite))
    return refs


def cmd_build(a: argparse.Namespace) -> int:
    overrides = dict(z.split("=", 1) for z in (a.zip or []))
    spec_map: dict[str, str] = {}
    if a.map:
        spec_map.update(json.loads(Path(a.map).read_text(encoding="utf-8")))
    for item in a.icon or []:
        k, _, v = item.partition("=")
        spec_map[k.strip()] = v.strip().strip('"')
    spec_map = {k: v for k, v in spec_map.items() if not k.startswith("_")}
    if not spec_map:
        sys.exit("Nothing to build: pass --map or --icon")

    deck_html = None
    if a.inject:
        deck_html = Path(a.inject).read_text(encoding="utf-8")
        pre, sprite, post = split_deck(deck_html)
        used = referenced_ids(pre + post)
        if a.prune:
            spec_map = {k: v for k, v in spec_map.items() if k in used}

    built: dict[str, str] = {}
    errors = 0
    zip_cache: dict = {}
    for sym_id, spec in spec_map.items():
        try:
            built[sym_id] = resolve_spec(sym_id, spec, overrides, zip_cache)
            print(f"  + {sym_id:22} <- {spec}", file=sys.stderr)
        except Exception as exc:
            errors += 1
            print(f"  x {sym_id:22} <- {spec}: {exc}", file=sys.stderr)

    if deck_html is not None:
        existing = {} if a.replace else {m.group(1): m.group(0) for m in SYMBOL_RE.finditer(sprite)}
        existing.update(built)
        if a.prune:
            existing = {k: v for k, v in existing.items() if k in used or k == "ph"}
            missing = sorted(i for i in used if i not in existing and not re.search(rf'\bid="{re.escape(i)}"', pre + post))
            if missing:
                print("  ! referenced but not built: " + ", ".join(missing), file=sys.stderr)
        write_lf(a.inject, pre + sprite_html(existing) + post)
        print(f"Injected {len(existing)} symbols into {a.inject}", file=sys.stderr)
    out = a.out or (None if a.inject else "sprite.html")
    if out:
        write_lf(out, sprite_html(built))
        print(f"Wrote {len(built)} symbols to {out}", file=sys.stderr)
    manifest = {k: spec_map[k] for k in built}
    if a.manifest:
        Path(a.manifest).write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return 1 if errors else 0


def cmd_search(a: argparse.Namespace) -> int:
    overrides = dict(z.split("=", 1) for z in (a.zip or []))
    indexes: dict[str, list[str]] = {}
    for pack in (p.strip() for p in a.packs.split(",")):
        if pack not in ZIP_PACKS:
            continue
        try:
            indexes[pack] = zip_svgs(pack_zip(pack, overrides))
        except Exception as exc:
            print(f"[{pack}] unavailable: {exc}")
    for term in a.terms:
        print(f"'{term}'")
        found = False
        for pack, names in indexes.items():
            hit, alts = resolve_in_pack(names, term)
            rows = ([hit] if hit else []) + alts
            for r in rows[: a.limit]:
                found = True
                print(f"    {pack}:{'/'.join(r.split('/')[-2:]) if '/' in r else r}")
            if len(rows) > a.limit:
                print(f"    ... {len(rows) - a.limit} more in {pack}")
        if not found:
            print("    (no match - try a shorter or older product name, e.g. 'Cognitive Search' for Azure AI Search)")
    print("Generic glyphs: fluent:<snake_name>:24:regular  catalog: "
          "https://github.com/microsoft/fluentui-system-icons/blob/main/icons_regular.md")
    return 0


def cmd_fetch(a: argparse.Namespace) -> int:
    overrides = dict(z.split("=", 1) for z in (a.zip or []))
    for pack in a.packs.split(","):
        pack = pack.strip()
        p = pack_zip(pack, overrides, force=a.force)
        print(f"{pack:14} {p}  ({len(zip_svgs(p))} svg)  source: {pack_source(pack)}")
    return 0


def cmd_list(a: argparse.Namespace) -> int:
    html = Path(a.inject).read_text(encoding="utf-8")
    pre, sprite, post = split_deck(html)
    used = referenced_ids(pre + post)
    syms = [m.group(1) for m in SYMBOL_RE.finditer(sprite)]
    for s in sorted(syms):
        print(f"{'used ' if s in used else 'UNUSED'}  {s}")
    missing = sorted(u for u in used if u not in syms and not re.search(rf'\bid="{re.escape(u)}"', pre + post))
    if missing:
        print("MISSING (referenced, no symbol): " + ", ".join(missing))
    return 1 if missing else 0


def cmd_gallery(a: argparse.Namespace) -> int:
    src = Path(a.source).read_text(encoding="utf-8")
    if START in src:
        _, src, _ = split_deck(src)
    syms = [(m.group(1), re.search(r'data-src="([^"]*)"', m.group(0))) for m in SYMBOL_RE.finditer(src)]
    cells = "".join(
        f'<figure><svg aria-hidden="true"><use href="#{i}"/></svg><figcaption><b>{i}</b>'
        f'<span>{esc_text(d.group(1)) if d else ""}</span></figcaption></figure>' for i, d in sorted(syms))
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Icon gallery</title><style>
body{{font:13px "Segoe UI",system-ui,sans-serif;margin:24px;color:#0e1c2f;background:#f3f6fa}}
h1{{font-weight:600;font-size:18px}} .g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}}
figure{{margin:0;background:#fff;border:1px solid #dde5ef;border-radius:12px;padding:12px;text-align:center;color:#0078d4}}
svg{{width:44px;height:44px}} figcaption b{{display:block;font-weight:600;color:#0e1c2f;margin-top:6px}}
figcaption span{{display:block;color:#66768b;font-size:10.5px;word-break:break-all}}</style></head><body>
<h1>{len(syms)} icons &middot; official sources in grey</h1>{src}<div class="g">{cells}</div></body></html>"""
    write_lf(a.out, page)
    print(f"Wrote {a.out} ({len(syms)} icons)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--packs", default="azure")
    f.add_argument("--force", action="store_true")
    f.add_argument("--zip", action="append", help="pack=PATH to a locally downloaded official zip")
    s = sub.add_parser("search")
    s.add_argument("terms", nargs="+")
    s.add_argument("--packs", default="azure,entra,powerplatform,fabric")
    s.add_argument("--limit", type=int, default=8)
    s.add_argument("--zip", action="append")
    b = sub.add_parser("build")
    b.add_argument("--map")
    b.add_argument("--icon", action="append", help="ID=SPEC, repeatable")
    b.add_argument("--out")
    b.add_argument("--inject", help="deck HTML with ICON-SPRITE markers")
    b.add_argument("--replace", action="store_true", help="drop symbols already in the deck first")
    b.add_argument("--prune", action="store_true", help="only keep symbols the deck references")
    b.add_argument("--manifest", help="write id->spec JSON for traceability")
    b.add_argument("--zip", action="append")
    l = sub.add_parser("list")
    l.add_argument("--inject", required=True)
    g = sub.add_parser("gallery", help="visual contact sheet of a deck's (or sprite file's) icons")
    g.add_argument("source", help="deck HTML or sprite HTML")
    g.add_argument("--out", default="icon-gallery.html")
    a = ap.parse_args()
    return {"fetch": cmd_fetch, "search": cmd_search, "build": cmd_build, "list": cmd_list,
            "gallery": cmd_gallery}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
