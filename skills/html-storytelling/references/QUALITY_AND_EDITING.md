# Quality and Editing

The completion gate for every deck, the fix playbook for QA findings, and the protocol
for editing existing decks without collateral damage. A beautiful slide with a missing
branch, an invented capability or an overlapping label fails.

## Contents
1. [The four gates](#1-the-four-gates)
2. [Running the checks](#2-running-the-checks)
3. [Fix playbook](#3-fix-playbook)
4. [Visual review checklist](#4-visual-review-checklist)
5. [Truth and coverage gate](#5-truth-and-coverage-gate)
6. [Exact-edit protocol](#6-exact-edit-protocol)
7. [Delivery checks](#7-delivery-checks)

## 1. The four gates

| Gate | Tool | Pass condition |
|------|------|----------------|
| Static | `scripts/check_deck.py deck.html --links` | 0 ERROR; every WARN fixed or consciously accepted (state which) |
| Render | `scripts/render_check.py deck.html --theme both --pdf` | 0 ERROR at 1920×1080, 1366×768 and 390×844 in light **and** dark (the theme toggle is always exposed), and PDF pages = slides; WARNs fixed or explained |
| Visual | You, looking at the contact sheets | Section 4 checklist holds on every slide |
| Truth | Storyboard + fact table | Section 5 holds; every claim sourced and current |

If a browser cannot run, say that visual and interaction checks are unverified; static
inspection is not equivalent.

## 2. Running the checks

```text
python <skill>/scripts/check_deck.py  "<deck>.html" --links
python <skill>/scripts/render_check.py "<deck>.html" --theme both --pdf
python <skill>/scripts/render_check.py "<deck>.html" --slides reference-architecture --sizes 1366x768 --no-shots
```

- `render_check.py` uses the installed Microsoft Edge in a fresh, isolated profile
  (`--browser chromium` after `python -m playwright install chromium` if Edge is absent).
  It emulates reduced motion so screenshots show final states, and exercises every
  animated-workflow player. While iterating, use `--slides` and `--theme light` for
  speed; run the full command before delivery.
- Output folder `<deck>-qa/`: per-viewport screenshots, `*-sheet-NN.png` contact sheets
  (desktop sizes and the 390×844 phone size), `print.pdf`, `render-report.json`. Open the
  sheets with your image viewer tool and inspect them; do not skip this step.
- Delete the QA folder before delivery unless the user wants it.

**Edit, don't regenerate.** After the first build, make every fix in the deck file itself.
Regenerating slides from the storyboard or an earlier draft silently reverts QA fixes;
if you must regenerate, re-apply the fixes and re-run both gates.

## 3. Fix playbook

| Finding | Meaning | Fix |
|---------|---------|-----|
| `overflow` | Text extends beyond the slide | Shorten copy, use `h2.compact`, split the slide, or move detail into a diagram |
| `clipped` "slide content is N px taller" | Content does not fit 810px | Remove a row, reduce to 3–4 cards, use `.split`, or split into two slides |
| `clipped` on an element | A container hides its content | Remove fixed heights; never add an inner scrollbar |
| `overlaps` text × text | Two labels collide | Reflow the grid, increase gaps, shorten one label |
| `overlaps` graphic sits on text | An SVG (art or diagram) covers HTML text | Fix its size/position; `svg.dia` sizing beats a plain class, so target `svg.dia.your-class` |
| `spills` | SVG label runs outside its tile | Widen the tile, use a tall tile, or shorten the label (ARCHITECTURE_DIAGRAMS § 5) |
| `crossings` line × label/icon | A connector passes through text or an icon | Reroute through a gutter, move the pin, or put the label in a `.pill` |
| `iconText` | An icon covers text | Move the icon or the text; keep 8–12px clearance |
| `truncated` | Ellipsis hides text (often the source footer) | Add `pb` to the slide so the footer wraps, or cite fewer links |
| `bands` (WARN) | One empty horizontal band covers more than 25% of the slide | Wrap the main block in `.fill`; for diagrams crop the viewBox or use `svg.dia.w`; enlarge the visual; or add meaningful content. Never pad with filler text |
| `phoneWarn` (WARN) | A wide diagram is unreadable on a phone and nothing explains it in text | Add a `.legend`, list or table below it (`phoneInfo` = already explained; no action) |
| nav or player errors | Engine missing or modified, or player markup incomplete | Start from the template; copy the `#flow-player` markup exactly |
| network request | The deck fetches something | Inline it or remove it; decks must be offline |
| PDF pages ≠ slides | An element after the slides adds height, or a slide overflows | Check for stray elements and `clipped` findings |
| check_deck `reference "#x" has no matching id` | Icon missing from the sprite, or a typo | `build_icon_sprite.py build --icon x=… --inject …`, or fix the id |
| check_deck emoji/dingbat | Glyph used as an icon | Replace with an official icon or a Fluent glyph |
| check_deck no source footer | Content slide without evidence | Add `.src` links, or `data-nosource` for opinion/plan slides |
| check_deck `intent bans this framing` | Slide uses framing its intent avoids (e.g. an ask or honest-limits slide in Innovation) | Reframe or remove the slide per [Deck intents](DECK_INTENTS.md); if the user explicitly wants it, set that slide's `data-intent` |
| check_deck intent `WARN` (missing ask, options, cues, questions) | The intent's required section is missing | Add the section from the intent's sequence |

Re-run the affected check after every fix until both scripts report 0 errors.

## 4. Visual review checklist

Scripts cannot judge design. On every contact sheet, confirm:

- The slide has **one dominant visual** and a clear reading order (eyebrow → headline → visual → takeaway).
- No large empty band: the main block is centred (`.fill`) and the slide feels balanced.
- The headline is a takeaway sentence and the bold phrase is the point.
- Icons are official, consistent per concept and labelled; no lookalike logos.
- Colour discipline: Azure plus at most one accent; amber only for warnings, egress and Preview.
- Diagrams: zones nest correctly, arrows carry meaning, pins match the legend.
- The title visual uses the recipe whose metaphor fits the story and is adapted to this
  deck (composition and caption changed, not only icons swapped).
- Motion is restrained (play one slide with motion enabled to confirm).
- Light theme first; the dark theme is legible if exposed.
- Customer-safe: no names, internal links, meeting chatter or private screenshots.

## 5. Truth and coverage gate

Compare the deck with the request, the supplied sources and your storyboard:

- Every requested topic, question and slide number is covered, in the agreed order.
- Every actor, stage, branch, decision and outcome of a workflow is present; small steps
  (normalise, assign, test, approve, clean up) are not silently dropped.
- Product claims distinguish "available capability" from "configured in this solution".
- GA/Preview/Retiring tags match today's official pages; numbers carry their date and source.
- Proposed architecture is labelled Proposed; demo-only stages are labelled.
- When the user asks to fix an ordering or a flow, update every affected diagram, caption,
  animation step and legend together.

## 6. Exact-edit protocol

1. Resolve the **named** file, not the newest similar file. If several candidates exist, ask.
2. Snapshot the source: slide count and the ordered `id`/`data-title` list, before any change.
   Interpret slide numbers against that snapshot (the counter shows `NN / total`).
3. Validate requested numbers and ranges; if a slide does not exist, stop and resolve it.
4. "Keep only" → compute the exact retained set; "remove" → its complement. Preserve
   order unless told to reorder.
5. "Another/new HTML" → write a new file and keep the original byte-identical. "This/same
   file" → edit in place.
6. Change only what was asked plus what depends on it (chapters, menu titles, anchors
   linking to removed slides, sprite pruning). Keep all other slides, styles, icons and
   behaviour unchanged.
7. Re-open the saved file: confirm count, order, first/last navigation and the user's deep
   link. A removed anchor must fall back to a valid slide.
8. For "change nothing else", diff the retained slide bodies against the original.
9. When copying slides from older decks, keep their ids; the template's legacy `--cp-*`
   aliases make older inline styles render on-system. Re-run the icon build with `--prune`
   so every referenced icon exists exactly once.

## 7. Delivery checks

- Save to the requested path; quote paths with spaces and ampersands (`-LiteralPath` in PowerShell).
- Without a destination, use the workspace `doc/` (or an existing presentations folder)
  for repository work, otherwise the session files folder. Never leave the only copy in a temp folder.
- One self-contained `.html` that opens by double-click with no server. Optional SVG/PNG/PDF exports only when asked.
- Verify the file exists, is non-empty and is the version you checked.
- Do not upload, publish, commit, push or deploy unless asked.
