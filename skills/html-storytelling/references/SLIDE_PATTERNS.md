# Slide Patterns

Copy-ready skeletons for composing slides inside `assets/deck-template.html`.
Each pattern also exists as a working sample slide in the template (id in brackets),
so you can copy from there when you need the full markup.

## Contents
1. [Slide anatomy](#1-slide-anatomy)
2. [Choosing a pattern](#2-choosing-a-pattern)
3. [Skeletons](#3-skeletons)
4. [Component reference](#4-component-reference)
5. [Budgets and layout rules](#5-budgets-and-layout-rules)

## 1. Slide anatomy

```html
<section class="slide" id="kebab-id" data-chapter="Govern" data-title="Menu title">
  <div class="head">
    <div class="eyebrow rv" style="--i:0">Govern · topic</div>
    <h2 class="rv" style="--i:1">Takeaway sentence with the <b>key phrase</b></h2>
    <p class="lede rv" style="--i:2">One or two sentences of context.</p>
  </div>
  <div class="fill rv" style="--i:3"> …one dominant visual… </div>
  <div class="callout rv" style="--i:4"><b>So what:</b> the implication.</div>
  <div class="src"><b>Sources</b><a href="https://learn.microsoft.com/...">Page title</a> · <a href="…">…</a></div>
</section>
```

| Attribute / class | Rule |
|-------------------|------|
| `id` | Unique kebab-case; becomes the deep link `#id`. Keep ids stable across revisions. |
| `data-chapter` | Consecutive slides with the same value form one progress segment and menu column. |
| `data-title` | Short menu/screen-reader title (≤ 6 words). |
| `data-nosource` | Only on opinion, plan or scenario slides with no external claim. |
| `.rv` + `--i` | Reveal order. Number top-to-bottom, 0–5. |
| `.slide.pb` | Use when the source footer needs two lines. |
| `.slide.brief` | Larger text for Q&A answer slides with more prose. |
| `.src` | Required on content slides: `SOURCES` label + official links, separated by ` · `. |

The engine adds the slide counter, ARIA roles, chapters, menu and deep links. Do not
hand-write numbers on slides.

## 2. Choosing a pattern

| The slide must… | Pattern | Template sample |
|-----------------|---------|-----------------|
| Open the deck | Title + original art | `#welcome` |
| Show the whole story at once | Track (journey) | `#big-picture` |
| Start a chapter | Chapter opener | `#ch-foundations` |
| List 3–6 capabilities | Icon cards grid | `#capabilities` |
| Explain a sequence | Arrow-row steps | `#request-path` |
| Compare options | Table with icon headers | `#runtime-choice` |
| Show what runs where | Resource-level architecture | `#reference-architecture` (see ARCHITECTURE_DIAGRAMS.md) |
| Prove a point with numbers | KPI + evidence | `#posture` |
| Guide a choice | Decision tree | `#decision-guide` |
| Bring in the customer's voice | Quote + before/after | `#customer-voice` |
| Propose a plan | Phased track + asks | `#next-steps` |
| Close with sources | References | `#references` |

## 3. Skeletons

### Title
```html
<section class="slide title" id="welcome" data-chapter="Opening" data-title="Deck title">
  <div class="title-grid">
    <div class="title-copy">
      <div class="eyebrow rv" style="--i:0">Briefing · Topic · Topic</div>
      <h1 class="rv" style="--i:1">First words <b>key phrase</b> last words</h1>
      <p class="lede rv" style="--i:2">Who this is for and what they will be able to decide.</p>
      <div class="title-meta rv" style="--i:3">
        <div><b>Audience</b><span>Prepared for</span></div>
        <div><b>Month YYYY</b><span>Sources verified</span></div>
      </div>
    </div>
    <div class="title-art" aria-hidden="true"><!-- original SVG: adapt the orbit from the template --></div>
  </div>
</section>
```

### Track (journey, roadmap)
```html
<div class="fill rv" style="--i:3">
  <div class="track lg" style="--cols:5">
    <div class="card stop"><span class="pin">1</span><svg class="ic" aria-hidden="true"><use href="#az-lz"/></svg>
      <span class="when">Ground</span><h4>Landing zone</h4><p>One sentence.</p></div>
    <!-- 3–5 stops -->
  </div>
</div>
```

### Chapter opener
```html
<section class="slide chapter" id="ch-govern" data-chapter="Govern" data-title="Chapter 3 · Govern">
  <div class="big" aria-hidden="true">03</div>
  <div class="eyebrow rv" style="--i:0">Chapter 03</div>
  <h2 class="rv" style="--i:1">Chapter promise with <b>the outcome</b></h2>
  <p class="lede rv" style="--i:2">One sentence.</p>
  <div class="agenda rv" style="--i:3"><span class="chip az"><svg aria-hidden="true"><use href="#az-policy"/></svg>Topic</span></div>
  <svg class="chapter-art dia rv" style="--i:4" viewBox="0 0 440 300" aria-hidden="true"><!-- signal mesh --></svg>
</section>
```

### Icon cards
```html
<div class="fill rv" style="--i:3"><div class="grid g3">
  <div class="card"><div class="ichead"><svg aria-hidden="true"><use href="#az-search"/></svg><h4>Name</h4>
    <span class="tag ga">GA</span></div><p>One sentence, ≤ 18 words.</p></div>
</div></div>
```

### Arrow-row steps
```html
<div class="fill rv" style="--i:3"><div class="grid arrowrow" style="grid-template-columns:repeat(5,minmax(0,1fr))">
  <div class="step"><div class="n">1</div><svg class="ic" aria-hidden="true"><use href="#entra-id"/></svg>
    <h4>Verb</h4><p>One sentence.</p></div>
</div></div>
```

### Comparison table
```html
<div class="fill rv" style="--i:3"><table class="t roomy">
  <thead><tr><th style="width:19%">Criterion</th><th><svg aria-hidden="true"><use href="#az-appsvc"/></svg>Option A</th><th>…</th></tr></thead>
  <tbody><tr><td>Row label</td><td data-label="Option A">Value</td><td data-label="Option B">Value</td></tr></tbody>
</table></div>
```
`data-label` on each value cell is required: phones show tables as labelled rows.

### KPI evidence
```html
<div class="split rv" style="--i:3">
  <div class="stack"><div class="grid g3">
    <div class="card"><div class="kpi">7<small>private</small></div><p style="margin-top:10px">What the number means.</p></div>
  </div><ul class="ticks"><li>Supporting fact.</li></ul></div>
  <div class="stack"><div class="card tint">…</div><div class="callout warn"><b>Watch-out:</b> …</div></div>
</div>
```
Only use numbers you can source or derive from the deck's own architecture.

### Decision tree
Use the `#decision-guide` SVG: `rect.box.q` for questions, `rect.box.hl` for outcomes,
`path.ln` with a slide-unique marker id, `text.lbl` for Yes/No. Keep the tree flush
left in its viewBox (no empty margins) so it scales up.

### Quote and before/after
```html
<div class="split narrow rv" style="--i:2">
  <div class="stack" style="gap:28px"><p class="quote">Short customer-voice sentence.</p>
    <div class="persona"><div class="av"><svg aria-hidden="true"><use href="#f-person"/></svg></div>
      <div><b>Role, never a real name</b><span>Illustrative persona</span></div></div></div>
  <div class="vs"><div class="card">…<ul class="ticks x">…</ul></div><div class="mid">VS</div>
    <div class="card tint">…<ul class="ticks">…</ul></div></div>
</div>
```

### References
```html
<section class="slide" id="references" data-chapter="Next steps" data-title="References">
  <div class="head">
    <div class="eyebrow rv" style="--i:0">References</div>
    <h2 class="rv" style="--i:1">Every claim, <b>traceable to its source</b></h2>
    <div class="rv" style="--i:2;margin-top:16px"><span class="stamp"><svg aria-hidden="true"><use href="#f-check"/></svg>Verified against official documentation · 28 October 2026</span></div>
  </div>
  <div class="fill rv" style="--i:3"><div class="refs">   <!-- add style="--cols:3" for 5–6 groups -->
    <div class="group"><h4><svg aria-hidden="true"><use href="#az-apim"/></svg>Chapter or topic</h4><ul>
      <li><a href="https://learn.microsoft.com/…">Exact page title</a> <span>Site or product</span></li>
    </ul></div>
  </div></div>
</section>
```
One group per chapter (2–6 groups, ≤ 5 links each), group icon = the chapter's hero
icon, page titles copied exactly. Put status notes (for example a preview/GA conflict)
on the slide that makes the claim, not here. The references slide is exempt from the
word budget. Do not nest `<section>` inside a slide.

### Wide diagram with content below
```html
<div class="fill rv" style="--i:2">
  <svg class="dia w" viewBox="0 0 1260 300" role="img" aria-label="…">…</svg>
  <div class="grid g3">…cards…</div>
</div>
```
`svg.dia.w` takes the full width at its natural height, so the diagram and the blocks
below it stay together and centre as a group. Use `.dia-wrap` only when the diagram
should take all the remaining height.

## 4. Component reference

| Class | Purpose |
|-------|---------|
| `.card` `.tint` `.solid` | Content blocks; `.solid` at most once per slide |
| `.ichead` | Icon (34px) + heading row inside a card; a `.tag` floats right |
| `.ic` | Standalone 40px icon (absolute top-right inside `.step` / `.track .stop`) |
| `.tag` `.ga` `.pv` `.no` `.ai` | Status chips: GA, Preview, Retiring/No, AI |
| `ul.ticks` `.sm` `.x` | Square Azure bullets; `.x` = red round bullets for "today/problems" |
| `.callout` `.warn` `.ok` | Takeaway panel with diamond marker |
| `.kpi` + `small` | Big numeral with unit label |
| `table.t` `.roomy` | Tables; `.yes` green emphasis |
| `.step` `.arrowrow` | Numbered steps with chevrons between them |
| `.track` `.lg` `.stop` `.pin` `.when` | Journey / roadmap with travelling signal |
| `.chip` `.az` / `.iconrow` | Icon pills |
| `.quote` `.persona` `.vs` | Customer voice and comparisons |
| `.legend` (`--cols`) | Numbered explanation row under diagrams |
| `.refs` (`--cols`) `.group` `.stamp` | References slide: grid of tinted group cards, verification stamp |
| `svg.dia` / `svg.dia.w` / `.dia-wrap` | Diagram canvas; `.w` = full width at natural height; `.dia-wrap` = fill remaining height |
| `text.mono` (inside SVG) | Monospace resource names, SKUs and policy names in diagrams |
| `.player` `[data-player]` `[data-step]` | Animated workflow (see STORY_MODES.md) |
| `.grid .g2…g6`, `.split .wide/.even/.narrow`, `.stack`, `.fill` | Layout |
| `.label` `.mono` `.muted` `.small` `.xs` `.tnum` | Text utilities |

## 5. Budgets and layout rules

- One message per slide; the headline states it. If you need "and", consider two slides.
- Content slide ≤ ~140 visible words (excluding the source footer); brief slides ≤ ~210;
  the references slide is exempt.
- Cards: heading ≤ 5 words, body ≤ 18 words. Steps: 3–6. Track stops: 3–5. Table: ≤ 6 rows × 4 columns.
- Wrap the dominant visual in `.fill` so it sits centred in the remaining height. No single
  empty band should exceed a quarter of the slide: `render_check.py` warns (`bands`), and
  the fix is a larger visual, `.fill`, or more meaningful content, never filler text.
- Never put a scrolling panel inside a slide. Split the content instead.
- No inline font sizes below 11px; diagram labels ≥ 11.5px.
- Use inline `style` only for `--i`, `--cols`, grid column counts and small spacing tweaks.
- Keep slide ids stable; revisions should not renumber or rename unrelated slides.
