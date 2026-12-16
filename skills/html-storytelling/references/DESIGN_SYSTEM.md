# Design System — "Azure Daylight"

The visual contract for default Azure Daylight decks, implemented in
`assets/deck-template.html`. This file explains the intent so slides stay on-system
when you compose new ones.
**Change tokens, never hard-code colours or fonts inside a slide.**

This is the **default Azure profile**. Explicit GitHub branding selects
`data-brand="github"` in the same template; [GitHub profile](GITHUB_BRAND.md) replaces
the Azure palette, type treatment and signature motifs while retaining the slide engine.
Use `?brand=github` for a visual preview, not a content conversion.
Primer governs the GitHub profile's functional UI roles and interactions; the bundled
[GitHub DESIGN.md](../assets/github-DESIGN.md) is its reusable design contract.

## Contents
1. [Principles](#1-principles)
2. [Colour](#2-colour)
3. [Typography](#3-typography)
4. [Space, shape and depth](#4-space-shape-and-depth)
5. [Motion](#5-motion)
6. [Signature motifs](#6-signature-motifs)
7. [Original visual recipes](#7-original-visual-recipes)
8. [Anti-generic rules](#8-anti-generic-rules)
9. [Dark theme and accessibility](#9-dark-theme-and-accessibility)

## 1. Principles

| Principle | What it means on a slide |
|-----------|--------------------------|
| Light, Azure-native | Cool paper background, white slide card, Azure blue as the only strong hue. |
| Evidence-first | Every claim is short, specific and traceable to an official source in the footer. |
| Visual-first | One dominant visual per slide (diagram, track, table, KPI). Prose supports it. |
| Custom, not template | Signature motifs + an original, topic-specific title visual in every deck. |
| Quiet motion | Motion explains sequence or flow; it never decorates. |
| One file, offline | No CDNs, web fonts, remote images or runtime fetches. |

## 2. Colour

Cool neutrals carry ~70% of every slide, Azure tints ~20%, solid Azure and one
accent ~10%. Status colours appear only for status.

| Token | Light | Role |
|-------|-------|------|
| `--paper` | `#f2f6fa` | Page backdrop behind the slide card |
| `--surface` / `--surface-2` | `#ffffff` / `#f6f9fc` | Slide card, cards / soft panels |
| `--ink` / `--ink-2` / `--ink-3` | `#0e1c2f` / `#43536a` / `#5f6f84` | Text: primary, secondary, captions (all ≥ 4.5:1 on white) |
| `--line` / `--line-2` | `#dce4ee` / `#b5c3d3` | Hairlines / strong outlines |
| `--azure-50 … 800` | `#eff6fc … #004578` | Fluent communication-blue ramp |
| `--az` | `#0078d4` | Primary: emphasis, active, flows, pins |
| `--az-deep` | `#005a9e` | Labels and emphasis text on tints |
| `--az-ink` | mix of Azure + ink | Bold words inside headlines (`<b>`) |
| `--az-soft` / `--az-softer` / `--az-line` / `--az-mid` | derived | Highlight fill / tint fill / tinted border / connector stroke |
| `--cyan` | `#50e6ff` | Signal glow only (spectrum rule, washes). Never text on white. |
| `--indigo` | `#5b5fc7` | Optional AI/intelligence accent (`.tag.ai`, `.flow.ai`) |
| `--teal` | `#038387` | Optional data-movement accent |
| `--ok` / `--warn` / `--warn-mark` / `--bad` | `#107c10` / `#8a5300` / `#ffb900` / `#c50f1f` | GA, Preview text / amber marks (egress, warnings) / retiring, risks |

Rules
- At most **one** secondary accent (indigo *or* teal) per slide besides Azure.
- Amber (`--warn-mark`) is reserved for warnings, internet egress and Preview.
- Derived roles use `color-mix()` from base tokens, so the dark theme only swaps bases.
- Official product icons keep their own colours. Fluent glyphs inherit `currentColor` (Azure).

## 3. Typography

Distinct but offline: every family below ships with Windows 11 and has macOS fallbacks.
Verified in Edge: `Segoe UI Variable Display/Text` (true variable weights),
`Bahnschrift SemiCondensed` (variable weights 300–700), `Cascadia Mono`, `Sitka Heading/Text`.
`Aptos` is a cloud font and is **not** reliably installed, so it is not used.

| Role token | Stack (first available wins) | Used for |
|------------|------------------------------|----------|
| `--font-display` | Segoe UI Variable Display → Segoe UI → SF Pro Display → system | Headlines, KPI numerals |
| `--font-text` | Segoe UI Variable Text → Segoe UI → SF Pro Text → system | Body, cards, diagram text |
| `--font-label` | Bahnschrift SemiCondensed → Bahnschrift → DIN Alternate → Avenir Next Condensed | Eyebrows, tags, table headers, pins, chapter numerals, counters |
| `--font-mono` | Cascadia Mono → Cascadia Code → SF Mono → Consolas | Code, resource names, SKUs, CLI |
| `--font-serif` | Sitka Heading → Sitka Text → Iowan Old Style → Charter → Georgia | Customer quotes only |

The signature pairing: **light-weight display headlines with semibold Azure-ink
emphasis**, **condensed engineering labels in tracked caps**, and **serif italics for
the customer's voice**.

Type scale (stage pixels at 1440×810; the stage scales to the screen):

| Element | Size / weight / tracking |
|---------|--------------------------|
| Title `h1` | 66px / 300 / -0.035em, emphasis `<b>` 600 Azure on its own line |
| Chapter `h2` | 68px / 300 / -0.03em, outline numeral 240px Bahnschrift |
| Slide `h2` (`.compact`) | 40px (34px) / 300 / -0.022em, `<b>` 600 `--az-ink` |
| Lede | 19–22px / 1.5 / `--ink-2` |
| Card `h3` / `h4` | 20px / 16.5px, 600 |
| Body | 15–15.5px / 1.5 (brief slides 17px) |
| Labels | 12–14px Bahnschrift caps, tracking .12–.16em |
| Diagram text | 13px (titles 12.5px 600), labels 11.5px — **never below 11px** |
| KPI | 56px / 250 / tabular numerals, unit in label font |

Headlines use `text-wrap: balance`; paragraphs `text-wrap: pretty`. Numbers in
tables, counters and KPIs use tabular figures.

Optional brand-font embedding: only if the user needs identical rendering on
non-Windows machines, embed a font whose licence allows embedding (for example an
OFL font) as a base64 `@font-face` and keep the total under ~300 KB. Never link a
font CDN.

## 4. Space, shape and depth

- 4px base rhythm; slide padding `48px 64px 46px` (`.pb` adds room for a long footer).
- Radii: `--r` 10px (controls, tables), `--r-card` 16px, `--r-slide` 22px.
- Two shadows only: `--shadow-card` (soft, tinted) and `--shadow-slide`.
- Cards: 1px `--line` border + soft shadow; `.tint` cards lose the shadow; `.solid` cards are rare (one per slide at most).
- Grids: `.g2`–`.g6`, `.split` (`.wide`, `.even`, `.narrow`), `.fill` centres the main block in leftover height.

## 5. Motion

| Motion | Spec | Purpose |
|--------|------|---------|
| Slide change | opacity + 28px translateX, 450–550ms, `cubic-bezier(.2,.7,.2,1)` | Direction of travel |
| Reveal `.rv` | 14px rise + fade, 600ms, stagger `--i` × 90ms (max ~6 steps) | Reading order |
| Diagram groups `.g-rv` | fade, stagger × 110ms | Build the architecture zone by zone |
| Flows `.flow` | dash offset loop, 1.4s linear | Direction of data/requests |
| Track signal | soft highlight travelling along a timeline, 4.2s | Progression |
| Pulse ring `.pulse` | scale 1→1.16, 2.6s | One focal point per slide, max |
| Orbit | 90s / 120s rotation, icons counter-rotate | Title art only |

Animations run only on the active slide, pause SVG SMIL off-slide, and collapse to a
complete static state under `prefers-reduced-motion`. Never: bounce, spring, parallax,
typewriter text, counting-up numbers, auto-advancing slides, autoplay media, or
animating layout properties (width/height/margin/padding); use transform and opacity.

## 6. Signature motifs

These make a deck recognisably *ours* rather than a template. Keep them all.

1. **Spectrum rule** — 4px Azure → light-blue → cyan gradient on the top edge of each slide.
2. **Registration mark** — a thin blueprint corner mark at the slide's top-right.
3. **Eyebrow with leading rule** — Bahnschrift caps, Azure, preceded by a 28px gradient rule; format `Chapter · topic`.
4. **Light/semibold headline** — light display weight with the key phrase in semibold Azure ink.
5. **Outline chapter numerals** — huge stroked Bahnschrift numerals on chapter openers.
6. **Diamond callout marker** — hairline tinted panel with a small rotated-square marker (no thick side border).
7. **Numbered pins on flows** — Azure discs on connectors, explained by a matching legend row.
8. **Source footer** — `SOURCES` label + official links on every content slide, slide counter at right.
9. **Chapter progress bar** — segmented by chapter in the bottom bar, with a slide menu (M).

## 7. Original visual recipes

Every deck needs at least one original visual built from CSS/SVG primitives and
official icons, specific to the topic (not clip art, not a stock illustration). The
recipes below are **starting geometry, not finished art**: pick the one whose metaphor
matches the story, then make it this deck's own by changing what the core, nodes and
caption represent, the number of nodes or rings, and adding one element that only this
topic has. Swapping icons alone does not make a visual original, and two decks for the
same audience should not share the same title geometry.

| Story shape | Recipe |
|-------------|--------|
| A platform with capabilities around one core | Orbit (template `#welcome`) |
| Many callers governed through one control point (gateway, identity, policy) | Gate |
| Layers that build on each other (landing zone → platform → apps) | Layer stack |
| Several inputs converging on one outcome (chapter openers) | Signal mesh (template `#ch-foundations`) |
| A journey or roadmap | Track (template `#big-picture`) |

Give every `<defs>` id in title art a recipe prefix (`ttl-`, `gt-`, `ls-`) so it cannot
collide with another slide.

**Orbit.** Core hexagon = the hero service; inner orbit = the capabilities this deck
covers; outer orbit = governance and platform services; caption = 4–5 nouns in label
caps. Centre 360,405 with radii 170/285. Make it yours: change the node counts (3–6 per
ring), drop the outer ring for a focused topic, or add a third ring of data sources.

**Signal mesh.** Three source nodes flowing into a hexagon hub. Use the chapter's topics
as nodes and its outcome as the hub.

**Gate** (tested in the title-art panel, 720×810):

```html
<svg viewBox="0 0 720 810" class="dia" aria-hidden="true">
  <defs><pattern id="gt-grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" style="stroke:var(--az);stroke-opacity:.09"/></pattern></defs>
  <rect width="720" height="810" fill="url(#gt-grid)"/>
  <circle cx="360" cy="405" r="150" class="ring pulse"/>
  <g class="g-rv" style="--i:0">
    <circle cx="130" cy="255" r="36" class="box az"/><use href="#f-people" x="110" y="235" width="40" height="40" class="ico"/>
    <circle cx="130" cy="405" r="36" class="box az"/><use href="#az-appsvc" x="110" y="385" width="40" height="40"/>
    <circle cx="130" cy="555" r="36" class="box az"/><use href="#az-func" x="110" y="535" width="40" height="40"/>
    <text x="130" y="640" class="t2 c">CALLERS</text>
  </g>
  <path class="flow" d="M168 255C240 255 252 362 304 382"/><path class="flow" d="M168 405H304"/>
  <path class="flow" d="M168 555C240 555 252 448 304 428"/>
  <g class="g-rv" style="--i:1">
    <rect x="308" y="285" width="104" height="240" rx="22" class="box hl"/>
    <use href="#az-apim" x="332" y="318" width="56" height="56"/>
    <use href="#f-key" x="322" y="410" width="22" height="22" class="ico"/>
    <use href="#f-gauge" x="349" y="410" width="22" height="22" class="ico"/>
    <use href="#f-eye" x="376" y="410" width="22" height="22" class="ico"/>
    <text x="360" y="482" class="t2 c">GATE</text>
  </g>
  <path class="flow" d="M416 382C468 362 480 255 552 255"/><path class="flow" d="M416 405H552"/>
  <path class="flow" d="M416 428C468 448 480 555 552 555"/>
  <g class="g-rv" style="--i:2">
    <circle cx="590" cy="255" r="36" class="box"/><use href="#az-models" x="570" y="235" width="40" height="40"/>
    <circle cx="590" cy="405" r="36" class="box"/><use href="#az-openai" x="570" y="385" width="40" height="40"/>
    <circle cx="590" cy="555" r="36" class="box"/><use href="#az-foundry" x="570" y="535" width="40" height="40"/>
    <text x="590" y="640" class="t2 c">MODELS</text>
  </g>
  <text x="360" y="740" class="t2 c">MANY CALLERS · ONE GOVERNED DOOR · ANY MODEL</text>
</svg>
```

Adapt the three policy glyphs inside the gate to what the gate enforces (identity, quota,
logging, content safety, routing) and the outer columns to the real callers and targets.

**Layer stack** (tested): three stacked plates, bottom to top.

```html
<svg class="dia" viewBox="0 0 720 810" aria-hidden="true">
  <g class="g-rv" style="--i:0"><path d="M120 540H520L600 620H200Z" class="box zone2"/>
    <use href="#az-lz" x="236" y="556" width="44" height="44"/><text x="292" y="586" class="t2">LANDING ZONE</text></g>
  <g class="g-rv" style="--i:1"><path d="M120 380H520L600 460H200Z" class="box az"/>
    <use href="#az-apim" x="236" y="396" width="44" height="44"/><text x="292" y="426" class="t2">PLATFORM SERVICES</text></g>
  <g class="g-rv" style="--i:2"><path d="M120 220H520L600 300H200Z" class="box hl"/>
    <use href="#az-agentsvc" x="236" y="236" width="44" height="44"/><text x="292" y="266" class="t2">APPS AND AGENTS</text></g>
  <path d="M360 300V380M360 460V540" class="flow"/>
</svg>
```

**Journey track.** `.track` with numbered pins and a travelling signal.

For other topics invent a new metaphor (a factory line for CI/CD, a funnel for data
pipelines, concentric rings for defence in depth) from the same primitives: `.box`
variants, `.flow`, `.pin`, `.t2` labels and official icons. Render the title slide with
`render_check.py --slides <title-id>` and look at it before moving on.

## 8. Anti-generic rules

These are the recurring tells of generated, template-looking pages. Avoid them.

| Avoid | Do instead |
|-------|-----------|
| Thick coloured border on one side of a card ("side tab") | Hairline border + diamond marker, or a tinted panel |
| Decorative hairline grid as a page background | Plain paper with soft Azure washes; grids only *inside* blueprint/diagram canvases |
| Emoji, dingbats (✓ ★ ⚠), clip art, stock icons | Official product icons; Fluent glyphs for concepts |
| Gradient text, neon glows, heavy glassmorphism | Solid ink text; one subtle glow behind the title art |
| Identical card grids with no hierarchy | Lead with one dominant visual; vary scale; use tracks, tables, diagrams |
| Centred text everywhere | Left-aligned reading edge; centre only short labels in diagrams |
| Hype words: revolutionary, seamless, unlock, empower, game-changing | Concrete nouns, numbers with units, named services |
| Overused web fonts (Inter, Roboto, Poppins) from a CDN | The offline type system above |
| Animating width/height/padding | Transform and opacity |

## 9. Dark theme and accessibility

- The default follows the viewer's system light/dark preference, including changes while
  the deck is open. The top-bar toggle saves an explicit choice per file; a valid
  `?theme=light` or `?theme=dark` takes precedence over that saved choice. If storage is
  blocked, a manual choice still applies for the current view.
- Contrast: body text ≥ 4.5:1, large text ≥ 3:1. `--ink-3` is the lightest text colour allowed.
- State is never colour-only: tags carry words (GA, Preview), flows carry pins and legend text.
- Every diagram `<svg>` has `role="img"` and an `aria-label` sentence describing the flow;
  decorative SVG gets `aria-hidden="true"`.
- Hidden slides are `inert`; keyboard focus is visible (`:focus-visible` Azure outline).
