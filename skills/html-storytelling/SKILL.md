---
name: html-storytelling
description: >-
  Create and revise standalone HTML presentations, architecture diagrams and visual
  stories: 16:9 decks or one-page explainers, offline typography, subtle animation,
  official SVG icons and source-backed claims. Azure Daylight is the default; GitHub
  branding is an opt-in path for GitHub-centric builds, with Primer semantic tokens,
  Octicons and GitHub Well-Architected recommendations. Deck intents shape the
  story: pitch, innovation/vision, industry use cases, decision brief, technical
  deep-dive, demo walkthrough, discovery workshop or a hybrid. Use for HTML decks,
  slides, briefings, architecture walkthroughs, animated workflows, one-page visuals,
  "GitHub theme", "GitHub branding", "Azure blue light theme", "PowerPoint style",
  "official SVG icons", "resource level architecture", "keep/remove/copy slides" or
  "save the HTML", even without naming the skill. Bundles template, icon builder and
  QA scripts. Not for .pptx files, CI/CD YAML or application UI.
---

# HTML Storytelling · Azure Daylight and GitHub stories

Produce the finished artifact, not an outline: a single offline `.html` deck that looks
custom-designed, explains with visuals, and proves every claim with official sources.
The user should never have to repeat the style prompt. Apply the style contract below by
default; an explicit request or reference from the user (for example "match this dark
deck") takes precedence.

**Precedence:** for presentations, decks and one-page explainers this skill's template and
design system govern. If a generic HTML-artifact skill that mandates host theme variables
is also active, do not switch palettes or fonts; the template already defines the legacy
`--cp-*` variable names as aliases of the selected profile's tokens.

## What is bundled

`<skill>` means the folder that contains this `SKILL.md`. Everything needed is inside it.

| Path | What it is |
|------|------------|
| `assets/deck-template.html` | The design system and engine in one file, plus 13 sample slides (one per pattern). Always start from a copy. |
| `assets/icon-map.default.json` | Stable icon ids → official icon specs |
| `assets/github-slides.html` | GitHub build-story starter: sequencing, runner boundaries, deployment rules and sources |
| `assets/github-runners-slides.html`, `assets/github-governance-slides.html` | GitHub runner-hosting and enterprise-governance story starters |
| `assets/github-DESIGN.md` | Reusable Primer-led design contract; load for every GitHub story, adapt into project DESIGN.md only when asked |
| `assets/primer-primitives.json` | Pinned functional-token snapshot and provenance; already embedded with its MIT notice in the template |
| `scripts/build_icon_sprite.py` | Finds, downloads (once), sanitises and injects **official** icons as a `<symbol>` sprite |
| `scripts/check_deck.py` | Static gate: structure, icons, offline, emoji, sources, density, privacy, deck-intent framing, `--links` |
| `scripts/render_check.py` | Browser gate (Edge): overflow, overlaps, label spills, line crossings, navigation, player, print |
| `references/*.md` | Design system, patterns, architecture grammar, icons, evidence, modes, intents, QA, test cases |

## Prerequisites

- Python 3.9+. Once per machine: `pip install -r "<skill>/scripts/requirements.txt"`
  (Playwright for `render_check.py`, Pillow for contact sheets). `render_check.py` drives
  Microsoft Edge; without Edge run `python -m playwright install chromium` and pass
  `--browser chromium`.
- Internet for live documentation and the first icon download (packs are cached).
- No accounts, CDNs, web fonts, servers or other skills. On Windows, quote every path
  (folders often contain spaces or `&`).

## Style contract (defaults)

| Area | Default |
|------|---------|
| Format | PowerPoint-style deck: fixed 16:9 stage scaled to the screen, Previous/Next, counter, chapter progress, slide menu (M), full screen (F), keyboard and swipe, deep links, print one slide per page. |
| Theme | **Azure Daylight** light theme (cool paper, white slide card, Fluent Azure ramp); optional dark toggle. Tokens only — never hard-code colours. |
| Typography | Distinct but offline: Segoe UI Variable Display/Text (light headlines with semibold Azure emphasis), Bahnschrift SemiCondensed tracked caps for labels, Cascadia Mono for code, Sitka italics for customer quotes. |
| Palette | Cool neutrals ~70%, Azure tints ~20%, solid Azure + one accent ~10%; amber only for warnings/egress/Preview. |
| Original visual | Every deck gets a topic-specific CSS/SVG title visual: pick the recipe whose metaphor fits (orbit, gate, layer stack, signal mesh, track) and adapt its composition, not just its icons. |
| Motion | Subtle and meaningful: slide transitions, staggered reveals, flowing connectors, one pulse; all off under reduced motion. |
| Icons | Official Microsoft/GitHub SVGs only, via the icon builder. No emoji, dingbats, clip art or redrawn logos. |
| Diagrams | More visuals than prose; resource-level architecture with zones, subnets, private endpoints, numbered pins and a legend. |
| Evidence | Live official docs; GA/Preview exactly as shown; source footer on every content slide; references slide with verification date. |
| Copy | Crisp: takeaway headlines, ≤ ~140 words per slide, no hype words, no speaker notes, no names or internal chatter. |
| Portability | One self-contained `.html`; opens by double-click; no network at runtime. |
| Signature motifs | Spectrum rule, registration mark, eyebrow rule, outline chapter numerals, diamond callouts, pins on flows, source footer. Keep them. |

Details and rationale: [Design system](references/DESIGN_SYSTEM.md).
For explicitly GitHub-branded stories, [GitHub profile](references/GITHUB_BRAND.md)
overrides the Azure palette, typography and motifs, not the engine or evidence/QA rules.
**Primer is the design authority** for GitHub components: semantic Primitives tokens,
Octicons, and supported Primer React components for React-based pages. Project CSS only
composes the README-driven shell and content patterns Primer does not provide.
Offline decks use the bundled native HTML adapters, not a React runtime or custom
component library; see the [GitHub DESIGN.md](assets/github-DESIGN.md).

## Workflow

### 1. Route the request

| Request | Mode |
|---------|------|
| Slides, deck, PowerPoint style, previous/next, present | Deck (template as is) |
| One page, compact, see everything at once | Page mode: `<html … data-mode="page">` |
| Animate a workflow, step by step, factory | `[data-player]` inside a slide or section |
| Change an existing deck (keep/remove/copy/merge slides, restyle, fix overlap) | Revision: follow the exact-edit protocol |

Do not run a style questionnaire. Ask only about genuinely consequential gaps: an unknown
source file among several candidates, conflicting flows, or invalid slide numbers.
More in [Story modes](references/STORY_MODES.md).

**Select the deck intent** (why the deck exists), separately from the mode (how it is
shown). Any intent works in any mode.

| Intent | Story it tells | Close |
|--------|----------------|-------|
| `briefing` (default) | Answers a question or explains a topic | Recommendation |
| `pitch` | Generic business value and outcomes | The ask / next steps |
| `innovation` | Vision and art of the possible, told as a day in the life | Inspiring vision; never an ask, honest-limits or blockers slide |
| `industry` | Sector shifts and comparable, sourced peer use cases | Relevance to this audience |
| `decision` | One decision for an executive: options, recommendation, consequences | Approval and first step |
| `technical` | Architecture, security and data flows for a CIO or architects | Trade-offs and open questions |
| `demo` | The live scenario step by step with short presenter cues | Recap and fallback |
| `discovery` | Problem framing and questions to explore together | Workshop outputs |
| Hybrid | A lead intent plus borrowed sections, e.g. `innovation industry` | The lead's close |

Infer the intent from the request; ask once (one structured question) only when it is
genuinely unclear, otherwise state the choice in the hand-off. Record it as
`data-intent` on the root element (lead first for a hybrid). Each intent has its own arc,
slide sequence and framing to avoid; status labels stay quiet and inline in Innovation and
Pitch decks. Follow [Deck intents](references/DECK_INTENTS.md).

**Select the brand before storyboarding.** Azure Daylight remains the default.
Explicit GitHub branding/theme or GitHub-centric build stories select
`data-brand="github"` and require [GitHub profile](references/GITHUB_BRAND.md) plus
[GitHub DESIGN.md](assets/github-DESIGN.md).
An explicit Azure style or supplied reference wins. Do not infer GitHub branding from
repository hosting or the agent's name. Mixed stories follow the requested lead brand.
For GitHub architecture or recommendations, also load
[GitHub Well-Architected](references/GITHUB_WELL_ARCHITECTED.md): review the five pillars
and explain the relevant decisions, trade-offs and controls rather than adding logos.

### 2. Establish the truth

1. Read every supplied file, screenshot, transcript and existing deck first; treat them as
   leads, not as sources to quote.
2. Fetch the current official documentation (docs.github.com for GitHub products;
   learn.microsoft.com for Azure products). Use GitHub Learn's Well-Architected
   recommendations for design reasoning, not as a substitute for capability checks.
   Record each fact
   with its status, URL and today's date. Tag Preview only where the page says preview and
   GA only where it says generally available; unlabelled features get no tag.
3. Research directly for one or two product areas; beyond that, run bounded research
   subagents in parallel using the prompt template in
   [Content and evidence § 4](references/CONTENT_AND_EVIDENCE.md#4-research-workflow).
4. Never invent capabilities, numbers or status. Say "not documented as of <date>" instead.

### 3. Storyboard before building

Write a storyboard (intent in the header; per row: id, chapter, takeaway headline, pattern,
visual/icons, sources, which question it answers) to the session files folder. Follow the
intent's slide sequence. Check coverage: every requested topic
and customer question maps to a slide; chapters follow the overview order. Decks of eight
slides or fewer skip chapter openers.
Patterns: [Slide patterns § 2](references/SLIDE_PATTERNS.md#2-choosing-a-pattern).

### 4. Build from the template

```powershell
Copy-Item -LiteralPath "<skill>/assets/deck-template.html" -Destination "<out>/<Deck-Name>.html"
```

1. Set `<title>`, `<meta name="description">`, the top-bar brand text and the brand icon.
   Set root `data-brand="azure"` (default) or `data-brand="github"` for the selected profile,
   and `data-intent` for the selected intent.
   For GitHub stories, replace the Azure samples with `assets/github-slides.html` as a
   starter, then rewrite it for the actual request; never just recolor Azure content.
   Runner and governance starters are also bundled. Use original GitHub cover/section
   compositions from the design contract; Octicons are the default, not spot artwork.
2. Replace the sample slides with your storyboard. Copy a sample slide's markup when you
   reuse its pattern; delete samples you do not use; remove every `data-sample` attribute.
3. Give each slide a unique kebab-case `id`, `data-chapter` and `data-title`; keep
   `.rv` reveal order with `--i`; wrap the dominant visual in `.fill`.
4. Make the title visual specific to this topic: choose the recipe whose metaphor fits
   ([Design system § 7](references/DESIGN_SYSTEM.md#7-original-visual-recipes)) and change
   its composition and caption, not only the icons.
5. Draw architecture at resource level using
   [Architecture diagrams](references/ARCHITECTURE_DIAGRAMS.md): zones → subnets → tiles,
   orthogonal connectors in gutters, pins plus a legend, `role="img"` with an `aria-label`.
   Crop each viewBox to its drawing; a wide diagram with content around it uses
   `svg.dia.w` inside `.fill`, so no empty bands appear.
   GitHub-only diagrams use organization/repository, workflow, runner and environment
   boundaries from the GitHub profile, not invented Azure networking.
6. Put a `.src` footer with official links on every content slide (`data-nosource` only
   for opinion/plan/scenario slides). End with the references slide and verification stamp.
7. Do not rewrite the CSS tokens or the engine; compose with the existing classes.

### 5. Add official icons

```text
python "<skill>/scripts/build_icon_sprite.py" search "front door" "copilot studio"
python "<skill>/scripts/build_icon_sprite.py" build --map "<skill>/assets/icon-map.default.json" --inject "<deck>.html" --prune
python "<skill>/scripts/build_icon_sprite.py" build --icon az-purview="fabric:purview_24_color.svg" --inject "<deck>.html"
```

Use the stable ids (`az-*`, `entra-*`, `pp-*`, `fab-*`, `gh-*`, `gh`, `f-*`).
`gh-*` are Octicons UI glyphs, not logo lockups. Use text labels and respect trademark
permissions; the GitHub starter uses `gh-repo`, not a trademark as its own identity. Product icons are
never recoloured or redrawn; Fluent glyphs (`f-*`) are for concepts only. Missing icon →
[Official icons § 6](references/OFFICIAL_ICONS.md#6-when-an-icon-is-missing).

### 6. Pass the gates

```text
python "<skill>/scripts/check_deck.py" "<deck>.html" --links
python "<skill>/scripts/render_check.py" "<deck>.html" --theme both --pdf
```

`check_deck.py` also lints the `data-intent` framing (for example "the ask" or "honest
assessment" in an Innovation deck is an ERROR); reframe the slide rather than rewording
around the check. Fix every ERROR and review every WARN (empty `bands`, phone legibility), re-running until
both report 0 errors. Make fixes in the deck file itself; never regenerate slides from an
earlier draft, which silently reverts fixes. Then **open the contact sheets in
`<deck>-qa/` (desktop and phone) with your image viewer and review them** against the
visual checklist in [Quality and editing § 4](references/QUALITY_AND_EDITING.md#4-visual-review-checklist).
Delete the QA folder afterwards unless asked.

### 7. Deliver

Save to the requested path (default: the workspace `doc/` folder for repository work,
otherwise the session files folder). Return a clickable link to the actual file plus the
path; never only a localhost URL. Do not upload, commit or publish unless asked.

## Revising an existing deck

Resolve the exact named file, snapshot its slide ids and order, change only what was
asked (and what depends on it), keep the original when asked for "another/new" HTML, and
re-verify count, order and navigation. Full protocol:
[Quality and editing § 6](references/QUALITY_AND_EDITING.md#6-exact-edit-protocol).
Older decks that use `--cp-*` variables render on-system thanks to the template's legacy aliases.

## Error handling

| Problem | Response |
|---------|----------|
| Official page unreachable or ambiguous | Use other official pages; label the gap; never fill it from memory. |
| Icon pack download fails | Use the cache or `--zip pack=<official zip>`; otherwise `#ph` with a text label and tell the user which icons are missing. |
| Icon search returns the wrong file | Pin the exact file path in the map (`azure:<folder>/<file>.svg`). |
| Playwright or Edge missing | `pip install playwright`; try `--browser chromium` after installing it; if still impossible, run `check_deck.py` and state that visual checks are unverified. |
| `render_check` errors you cannot fix without cutting required content | Split the slide rather than shrinking text below the floor. |
| Supplied flow conflicts with the docs | Keep the supplied flow, flag the conflict on the slide or to the user, and ask before changing semantics. |
| Requested save path unavailable | Report it and save a clearly named copy elsewhere; never claim the requested path was used. |
| User wants a style the contract forbids (e.g. emoji icons) | Explain the trade-off once, then follow the user's explicit choice. |

## Output format

Keep the hand-off short:

> Created [Contoso-AI-Briefing.html](file:///C:/Decks/Contoso-AI-Briefing.html): briefing intent, 14 slides in 5 chapters, resource-level
> architecture, official icons, sources verified 28 Oct 2026. QA: 0 errors at
> 1920/1366/390, print 14 pages. Preview features are tagged on slides 6 and 9.

For revisions, state what changed and whether the original was preserved. No long QA dumps.

## Post-run reflection

After substantive work, silently check for a missed preference, factual gap, layout
defect or repeated correction. Treat new corrections as task-specific unless the user
makes them durable; update this skill (and add an acceptance case) only when the user
asks. Never store customer-specific facts in the skill.

## References

Load only what the current step needs.

| Reference | Read when |
|-----------|-----------|
| [Design system](references/DESIGN_SYSTEM.md) | Colour, type, motion, signature motifs, original visual recipes, anti-generic rules |
| [GitHub profile](references/GITHUB_BRAND.md) | GitHub brand selection, palette/type, build-story grammar, Octicons vs logos, GitHub evidence |
| [GitHub DESIGN.md](assets/github-DESIGN.md) | Primer authority, semantic UI roles, React components vs offline adapters, content-first composition |
| [GitHub Well-Architected](references/GITHUB_WELL_ARCHITECTED.md) | GitHub architecture, five-pillar design reviews, recommendations, trade-offs and evidence boundaries |
| [Slide patterns](references/SLIDE_PATTERNS.md) | Composing slides: anatomy, pattern choice, skeletons, components, budgets |
| [Architecture diagrams](references/ARCHITECTURE_DIAGRAMS.md) | Any architecture, network, identity or data-flow slide |
| [Official icons](references/OFFICIAL_ICONS.md) | Finding, building and using icons; name gotchas; missing icons |
| [Content and evidence](references/CONTENT_AND_EVIDENCE.md) | Story arc, writing, sourcing, research prompts, customer-safe rules, storyboard |
| [Story modes](references/STORY_MODES.md) | One-page explainers, animated workflows, walkthrough variants |
| [Deck intents](references/DECK_INTENTS.md) | Choosing pitch, innovation, industry, decision, technical, demo, discovery or hybrid; arcs, sequences, banned framing |
| [Quality and editing](references/QUALITY_AND_EDITING.md) | QA gates, fix playbook, visual checklist, exact edits, delivery |
| [Acceptance cases](references/ACCEPTANCE_CASES.md) | Testing changes to this skill |
