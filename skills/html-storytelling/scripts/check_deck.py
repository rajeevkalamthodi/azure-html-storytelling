#!/usr/bin/env python3
"""Static quality gate for a single-file HTML deck built from assets/deck-template.html.

Severity: ERROR fails the run (exit 1) · WARN must be reviewed · INFO is advisory.

  structure  slides, unique ids, data-title / data-chapter, leftover markers, sample slides
  icons      every href="#id" / url(#id) resolves; unused symbols; placeholder icon in use
  offline    no external script/style/font/image/iframe/fetch (hyperlinks in <a href> are fine)
  hygiene    emoji or dingbat glyphs used as icons; raster images; duplicate ids; TODO / lorem
  evidence   content slides without a source footer; "preview" wording without a Preview tag
  density    visible words per slide; inline font sizes below the readability floor
  privacy    e-mail addresses, internal share links, meeting chatter in a shareable deck
  intent     banned framing and missing sections for the deck intent (data-intent or --intent)
  links      --links: request every external link and report failures (needs network)

Usage: python check_deck.py deck.html [--links] [--intent innovation] [--max-words 140] [--json report.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF\uFE0F]")
SHAPES = re.compile("[\u25A0-\u25FF]")
PRIVATE_LINK = re.compile(r"https?://[^\s\"'<>]*(sharepoint\.com|teams\.microsoft\.com|seismic\.com|loop\.(cloud\.)?microsoft|outlook\.office|onedrive\.live|-my\.sharepoint)", re.I)
CHATTER = re.compile(r"\b(work iq (said|told|says)|according to (the )?(transcript|meeting)|as discussed (in|on|during)|meeting notes|per our call)\b", re.I)
LEFTOVER = re.compile(r"(@@[A-Z0-9]+@@|\bTODO\b|\bTBD\b|lorem ipsum|\{\{[^}]*\}\}|\bPLACEHOLDER\b)", re.I)

# Deck intents (references/DECK_INTENTS.md): framing each intent must never use.
INTENT_BANNED = {
    "briefing": [],
    "pitch": [r"\b(honest|brutal|hard) truth\b", r"\bto be (brutally )?honest\b"],
    "innovation": [
        r"\b(the|our|my|key) asks?\b", r"\bnext steps\b", r"\bcall to action\b", r"\bdecisions? (needed|required)\b",
        r"\bhonest(ly)?\b", r"\blimitations?\b", r"\bcaveats?\b", r"\bblockers?\b",
        r"\brisks? (and|&) mitigations?\b", r"\bkey risks\b", r"\brisk register\b", r"\bknown gaps\b", r"\bgap analysis\b",
        r"\bwhat (it|they|this) (can.?t|cannot) do\b", r"\bpricing\b", r"\blicensing\b", r"\breadiness (score|assessment)\b",
    ],
    "industry": [r"\ba (leading|major|top|large|global|well-known) (bank|insurer|retailer|manufacturer|hospital|provider|company|organi[sz]ation|firm|utility|airline|telco)\b"],
    "decision": [r"\bart of the possible\b", r"\bimagine a world\b", r"\bjourney\b"],
    "technical": [r"\bgame.?chang\w*", r"\bmagic(al)?\b", r"\bjust works\b", r"\bart of the possible\b"],
    "demo": [r"\bas you can see\b", r"\bsimply click\b", r"\bmagic(al)?\b"],
    "discovery": [r"\bour recommendation\b", r"\bwe recommend\b", r"\bthe solution is\b", r"\b(the|our) ask\b"],
}
INTENTS = sorted(INTENT_BANNED)


class DeckParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, dict]] = []
        self.slides: list[dict] = []
        self.cur: dict | None = None
        self.cur_depth = 0
        self.skip = 0          # inside script/style
        self.hidden = []       # depths of aria-hidden subtrees
        self.svg = []          # depths of svg subtrees
        self.src_depth = None  # depth of .src footer inside current slide
        self.ids: Counter = Counter()
        self.symbols: list[str] = []
        self.anchors: list[str] = []
        self.title = ""
        self.in_title = False
        self.root: dict = {}
        self.head_depth = None  # depth of h1/h2 inside current slide

    def _classes(self, a: dict) -> list[str]:
        return (a.get("class") or "").split()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self._open(tag, a, self_closing=tag in VOID)

    def handle_startendtag(self, tag, attrs):
        self._open(tag, dict(attrs), self_closing=True)

    def _open(self, tag, a, self_closing):
        cls = self._classes(a)
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag == "symbol" and a.get("id"):
            self.symbols.append(a["id"])
        if tag == "html":
            self.root = a
        if tag == "title" and not self.stack_has("svg"):
            self.in_title = True
        if tag == "a" and a.get("href", "").startswith("http"):
            self.anchors.append(a["href"])
        if tag == "section" and "slide" in cls and self.cur is None:
            self.cur = {"id": a.get("id", ""), "classes": cls, "title": a.get("data-title"), "chapter": a.get("data-chapter"),
                        "sample": "data-sample" in a, "nosource": "data-nosource" in a, "line": self.getpos()[0], "html": [], "svgtext": [], "src_links": 0,
                        "has_src": False, "pv_tag": False, "placeholder": 0, "raster": 0, "small_fonts": [], "refs": False,
                        "intent": a.get("data-intent"), "warn_callout": False, "cue": False, "dia": False, "heads": []}
            self.cur_depth = len(self.stack) + 1
        if self.cur is not None:
            c = self.cur
            if "refs" in cls:
                c["refs"] = True
            if "src" in cls:
                c["has_src"] = True
                self.src_depth = len(self.stack) + 1
            if tag == "a" and self.src_depth and a.get("href", "").startswith("http"):
                c["src_links"] += 1
            if "tag" in cls and "pv" in cls:
                c["pv_tag"] = True
            if "callout" in cls and "warn" in cls:
                c["warn_callout"] = True
            if "cue" in cls:
                c["cue"] = True
            if tag == "svg" and "dia" in cls:
                c["dia"] = True
            if tag in ("h1", "h2") and self.head_depth is None and not self_closing:
                self.head_depth = len(self.stack) + 1
                c["heads"].append("")
            if tag == "use" and a.get("href") == "#ph":
                c["placeholder"] += 1
            if tag == "img":
                s = a.get("src", "")
                if not (s.lower().endswith(".svg") or s.startswith("data:image/svg")):
                    c["raster"] += 1
            for m in re.finditer(r"font-size\s*:\s*([\d.]+)px", a.get("style", "")):
                if float(m.group(1)) < 11:
                    c["small_fonts"].append(m.group(1))
            if a.get("font-size") and re.fullmatch(r"[\d.]+", a["font-size"]) and float(a["font-size"]) < 11:
                c["small_fonts"].append(a["font-size"])
        if self_closing:
            return
        self.stack.append((tag, a))
        depth = len(self.stack)
        if tag in ("script", "style"):
            self.skip += 1
        if a.get("aria-hidden") == "true":
            self.hidden.append(depth)
        if tag == "svg":
            self.svg.append(depth)

    def stack_has(self, tag):
        return any(t == tag for t, _ in self.stack)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if tag == "title":
            self.in_title = False
        idx = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if idx is None:
            return
        while len(self.stack) > idx:
            t, _ = self.stack.pop()
            depth = len(self.stack) + 1
            if t in ("script", "style"):
                self.skip -= 1
            if self.hidden and self.hidden[-1] == depth:
                self.hidden.pop()
            if self.svg and self.svg[-1] == depth:
                self.svg.pop()
            if self.src_depth and depth == self.src_depth:
                self.src_depth = None
            if self.head_depth and depth == self.head_depth:
                self.head_depth = None
            if self.cur is not None and depth == self.cur_depth:
                self.slides.append(self.cur)
                self.cur = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.skip or self.cur is None or self.hidden or self.src_depth:
            return
        (self.cur["svgtext"] if self.svg else self.cur["html"]).append(data)
        if self.head_depth and self.cur["heads"]:
            self.cur["heads"][-1] += data


def check_links(urls: list[str]) -> list[tuple[str, str]]:
    def probe(u: str) -> tuple[str, str]:
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(u, method=method, headers={"User-Agent": "Mozilla/5.0 deck-link-check"})
                with urllib.request.urlopen(req, timeout=20) as r:  # noqa: S310 - checking the deck's own links
                    final = r.geturl()
                    note = ""
                    if "/previous-versions/" in final or "retired" in final.lower():
                        note = f" -> redirects to archived page {final}"
                    return u, f"{r.status}{note}"
            except urllib.error.HTTPError as e:
                if method == "HEAD" and e.code in (403, 404, 405, 429):
                    continue
                return u, f"HTTP {e.code}"
            except Exception as e:  # DNS, TLS, timeout
                if method == "HEAD":
                    continue
                return u, f"ERR {e.__class__.__name__}"
        return u, "ERR"
    with ThreadPoolExecutor(8) as ex:
        return list(ex.map(probe, sorted(set(urls))))


def main() -> int:
    for stream in (sys.stdout, sys.stderr):  # never crash on consoles that cannot encode slide text
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck")
    ap.add_argument("--links", action="store_true", help="request every external link (network)")
    ap.add_argument("--max-words", type=int, default=140, help="visible words per content slide, excluding the source footer (brief slides get +50%%)")
    ap.add_argument("--intent", help=f"deck intent, lead first for hybrids (overrides <html data-intent>): {', '.join(INTENTS)}")
    ap.add_argument("--json")
    a = ap.parse_args()

    raw = Path(a.deck).read_text(encoding="utf-8")
    p = DeckParser()
    p.feed(raw)
    findings: list[tuple[str, str, str]] = []

    def add(sev: str, where: str, msg: str) -> None:
        findings.append((sev, where, msg))

    # structure ---------------------------------------------------------------
    slides = p.slides
    if not slides:
        add("ERROR", "deck", 'no <section class="slide"> elements found')
    seen = Counter(s["id"] for s in slides)
    for s in slides:
        where = s["id"] or f"line {s['line']}"
        if not s["id"]:
            add("WARN", where, "slide has no id (deep links will use s1, s2 ...)")
        elif seen[s["id"]] > 1:
            add("ERROR", where, "duplicate slide id")
        if not s["title"]:
            add("WARN", where, "missing data-title (used by the slide menu and screen readers)")
        if not s["chapter"]:
            add("WARN", where, "missing data-chapter (drives the chapter progress bar)")
        if s["sample"]:
            add("WARN", where, "template sample slide still marked data-sample: replace its content or delete it")
    for k, v in p.ids.items():
        if v > 1:
            add("ERROR", "deck", f'id "{k}" is used {v} times (breaks <use>, markers and anchors)')
    for m in ("ICON-SPRITE:START", "ICON-SPRITE:END"):
        if m not in raw:
            add("WARN", "deck", f"marker <!-- {m} --> missing: icons cannot be rebuilt with build_icon_sprite.py")
    if "window.deck" not in raw:
        add("WARN", "deck", "deck engine API (window.deck) not found: render_check.py needs it")
    if "Replace with one sentence" in raw:
        add("WARN", "deck", "<meta name=description> still has template text")
    if p.title.strip().startswith("Contoso · Governed AI agents"):
        add("WARN", "deck", "<title> still has the template title")

    # icons ---------------------------------------------------------------------
    a_, b_ = raw.find("<!-- ICON-SPRITE:START -->"), raw.find("<!-- ICON-SPRITE:END -->")
    outside = raw[:a_] + raw[b_:] if a_ >= 0 and b_ > a_ else raw
    refs = set(re.findall(r'href="#([^"]+)"', outside)) | set(re.findall(r"url\(#([^)]+)\)", outside))
    for r in sorted(refs):
        if r and r not in p.ids:
            add("ERROR", "icons", f'reference "#{r}" has no matching id (icon or anchor will be blank)')
    unused = [s for s in p.symbols if s not in refs and s != "ph"]
    if unused:
        add("INFO", "icons", f"{len(unused)} unused symbols (run build_icon_sprite.py build ... --prune): {', '.join(unused[:12])}")
    for s in slides:
        if s["placeholder"]:
            add("WARN", s["id"], f"{s['placeholder']} placeholder icon(s) (#ph): replace with official icons or tell the user why")

    # offline -------------------------------------------------------------------
    offline = [
        (r"<script[^>]+\bsrc\s*=", "external <script src>"),
        (r"<link[^>]+href\s*=\s*[\"']?(https?:)?//", "external <link> (stylesheet/font/preconnect)"),
        (r"@import", "CSS @import"),
        (r"url\(\s*[\"']?(https?:)?//", "remote url() in CSS"),
        (r"<(img|image|use|source|video|audio)\b[^>]+(src|href)\s*=\s*[\"']?(https?:)?//", "remote media / icon reference"),
        (r"<iframe", "iframe"),
        (r"fonts\.googleapis|fonts\.gstatic|cdn\.jsdelivr|unpkg\.com|cdnjs\.", "CDN reference"),
    ]
    for pat, what in offline:
        for m in re.finditer(pat, raw, re.I):
            line = raw.count("\n", 0, m.start()) + 1
            add("ERROR", f"line {line}", f"not offline-safe: {what}")
    for script in re.findall(r"<script[^>]*>(.*?)</script>", raw, re.S | re.I):
        if re.search(r"\bfetch\(|XMLHttpRequest|sendBeacon|new WebSocket|import\(", script):
            add("ERROR", "script", "runtime network call in script (fetch/XHR/WebSocket/import)")

    # hygiene, evidence, density, privacy --------------------------------------
    for s in slides:
        sid = s["id"]
        html_text = " ".join(s["html"])
        all_text = html_text + " " + " ".join(s["svgtext"])
        words = len(re.findall(r"[A-Za-z0-9][\w'’.-]*", html_text))
        limit = int(a.max_words * (1.5 if "brief" in s["classes"] else 1))
        content = not any(c in s["classes"] for c in ("title", "chapter"))
        if EMOJI.search(all_text):
            add("ERROR", sid, f"emoji/dingbat glyph used ({''.join(sorted(set(EMOJI.findall(all_text))))}): use official SVG icons instead")
        if SHAPES.search(all_text):
            add("WARN", sid, "geometric glyphs (■●◆...) in text: use CSS/SVG markers or icons")
        if s["raster"]:
            add("WARN", sid, f"{s['raster']} raster image(s): only for real screenshots the user supplied; prefer SVG")
        if LEFTOVER.search(all_text):
            add("ERROR", sid, f"leftover placeholder text: {LEFTOVER.search(all_text).group(0)!r}")
        if content and not s["refs"] and words > limit:
            add("WARN", sid, f"{words} visible words (limit {limit}): cut prose, move detail to a diagram or another slide")
        if content and sid != "references" and not s["nosource"] and not (s["has_src"] and s["src_links"]):
            add("WARN", sid, "no source footer with an official link (<div class=\"src\">); mark opinion/plan slides data-nosource")
        if re.search(r"\bpreview\b", all_text, re.I) and not s["pv_tag"]:
            add("INFO", sid, "mentions 'preview' without a Preview tag (<span class=\"tag pv\">)")
        if s["small_fonts"]:
            add("WARN", sid, f"inline font sizes below 11px: {', '.join(sorted(set(s['small_fonts'])))}")
        if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", all_text):
            add("WARN", sid, "e-mail address in visible text")
        if CHATTER.search(all_text):
            add("WARN", sid, f"meeting/provenance chatter in a shareable deck: {CHATTER.search(all_text).group(0)!r}")
    for m in PRIVATE_LINK.finditer(raw):
        add("WARN", "links", f"internal/private link in deck: {m.group(0)[:90]}")

    # intent --------------------------------------------------------------------
    deck_intents = (a.intent if a.intent is not None else p.root.get("data-intent") or "").replace(",", " ").lower().split()
    for i in deck_intents + [x for s in slides for x in (s["intent"] or "").lower().split()]:
        if i not in INTENT_BANNED:
            add("ERROR", "intent", f'unknown intent "{i}" (use: {", ".join(INTENTS)})')
    deck_intents = [i for i in deck_intents if i in INTENT_BANNED]
    if deck_intents:
        lead = deck_intents[0]

        def label(s: dict) -> str:
            return f"{s['id'].replace('-', ' ')} {s['title'] or ''}"

        def slide_intent(s: dict) -> str:
            own = [i for i in (s["intent"] or "").lower().split() if i in INTENT_BANNED]
            return own[0] if own else lead

        for s in slides:
            si = slide_intent(s)
            text = " ".join([label(s), *s["html"], *s["svgtext"]])
            text = re.sub(r"\s+", " ", text.replace("\u2019", "'"))
            for pat in INTENT_BANNED[si]:
                m = re.search(pat, text, re.I)
                if m:
                    add("ERROR", s["id"], f'{si} intent bans this framing: {m.group(0)!r} (see references/DECK_INTENTS.md)')
            if si == "innovation" and s["warn_callout"]:
                add("ERROR", s["id"], "innovation intent: no .callout.warn; keep status labels quiet and inline (.tag)")
        lead_slides = [s for s in slides if slide_intent(s) == lead]
        everything = " ".join(t for s in slides for t in (*s["html"], *s["svgtext"]))
        if lead == "pitch" and not any(re.search(r"\bask\b|next step", label(s), re.I) for s in slides):
            add("WARN", "intent", "pitch intent: no slide whose id or title names the ask or next steps")
        if lead == "industry":
            cases = [s for s in slides if s["has_src"] and s["src_links"]
                     and re.search(r"use case|customer stor|case stud", label(s) + " " + " ".join(s["html"]), re.I)]
            if len(cases) < 2:
                add("WARN", "intent", f"industry intent: {len(cases)} sourced use-case slide(s); add at least two comparative use cases with official sources")
        if lead == "decision":
            if not any(re.search(r"option|alternative", label(s), re.I) for s in slides):
                add("WARN", "intent", "decision intent: no slide whose id or title names the options")
            if not any(re.search(r"recommend", label(s), re.I) for s in slides):
                add("WARN", "intent", "decision intent: no slide whose id or title names the recommendation")
        if "technical" in deck_intents and not any(s["dia"] for s in slides):
            add("WARN", "intent", "technical intent: no svg.dia architecture or data-flow diagram")
        if "demo" in deck_intents:
            for s in slides:
                if slide_intent(s) == "demo" and re.search(r"\bstep\b", label(s), re.I) and not s["cue"]:
                    add("WARN", s["id"], 'demo intent: step slide without a presenter cue (<div class="callout cue">)')
            if not re.search(r"\b(live|simulated|recorded)\b", everything, re.I):
                add("WARN", "intent", "demo intent: say whether the environment is live, simulated or recorded")
        if lead == "discovery":
            questions = sum(1 for s in lead_slides for h in [s["title"] or "", *s["heads"]] if h.strip().endswith("?"))
            if questions < 3:
                add("WARN", "intent", f"discovery intent: {questions} question headline(s); frame at least three questions to explore")

    # links ---------------------------------------------------------------------
    if a.links:
        for u, status in check_links(p.anchors):
            ok = status.startswith(("2", "3")) and "archived" not in status
            add("INFO" if ok else "WARN", "link", f"{status}  {u}")

    # report --------------------------------------------------------------------
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    findings.sort(key=lambda f: (order[f[0]], f[1]))
    counts = Counter(f[0] for f in findings)
    print(f"Deck: {a.deck}")
    if deck_intents:
        print(f"Intent: {' + '.join(deck_intents)}")
    print(f"Slides: {len(slides)}  |  symbols: {len(p.symbols)}  |  errors {counts['ERROR']}  warnings {counts['WARN']}  info {counts['INFO']}")
    by = defaultdict(list)
    for sev, where, msg in findings:
        by[sev].append(f"  [{where}] {msg}")
    for sev in ("ERROR", "WARN", "INFO"):
        if by[sev]:
            print(f"\n{sev}")
            print("\n".join(by[sev]))
    if a.json:
        Path(a.json).write_text(json.dumps([{"severity": s, "where": w, "message": m} for s, w, m in findings], indent=2), encoding="utf-8")
    return 1 if counts["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
