# Story Modes

One template, three ways to tell the story. Pick the mode from the user's words; keep
the same design system and QA scripts in every mode.

A mode is *how* the story is shown. *Why* it is told (pitch, innovation, industry,
decision, technical, demo, discovery or hybrid) is the separate deck intent in
[Deck intents](DECK_INTENTS.md); any intent works in any mode, so an Innovation story can
be a one-page explainer and a Demo walkthrough can be a deck with an animated workflow.

## Contents
1. [Choosing a mode](#1-choosing-a-mode)
2. [Slide deck (default)](#2-slide-deck-default)
3. [One-page explainer](#3-one-page-explainer)
4. [Animated workflow](#4-animated-workflow)
5. [Walkthrough variants](#5-walkthrough-variants)

## 1. Choosing a mode

| User says | Mode | How |
|-----------|------|-----|
| "slides", "deck", "PowerPoint style", "previous and next", "present" | Slide deck | Template as is |
| "one page", "single page", "see everything in one go", "compact", "scroll" | One-page explainer | `<html … data-mode="page">` |
| "animate the workflow", "show it step by step", "factory", "agents working" | Animated workflow | `[data-player]` component inside a slide (or a page section) |
| Deployment, configuration, source-code or meeting walkthrough | Deck unless one page was asked | Section 5 structures |

An animation can live inside a deck; it is not a reason to create a second file.
Changing mode keeps the content, order and flow intact.

## 2. Slide deck (default)

- Fixed 16:9 stage (1440×810) scaled to the window; top bar (brand, chapter, Slides
  menu, Full screen, theme) and bottom bar (counter, chapter progress, Previous/Next).
- Keyboard: ←/→, PageUp/PageDown, Space, Home/End, M (menu), F (full screen); swipe on touch.
- Every slide has a deep link `#id`; unknown hashes fall back to the first slide.
- Print/PDF: one slide per 16:9 page, chrome hidden, animations frozen in their end state.
- Phones (≤ 860px): slides reflow into a readable single column, one slide at a time.

## 3. One-page explainer

Set `data-mode="page"` on `<html>`. The same `<section class="slide">` blocks become
stacked sections with natural height and **one page scrollbar**:

- No Previous/Next, counter or full screen; the Slides menu jumps to sections; the chapter
  tag follows the section in view; reveals and flows animate as sections scroll into view.
- Lead with the connected overview (title + one diagram), then explain components in the
  same order. All required steps and branches stay visible — no tabs or dropdowns that
  hide parts of the flow; optional depth can sit in `<details>` below a diagram.
- Never use fixed-height viewers, nested `overflow: auto`, clipped SVGs or horizontal page
  overflow. "One page" means one continuous artifact, not a tiny diagram forced into one screen.
- `render_check.py` detects page mode and probes every section plus a full-page screenshot.

## 4. Animated workflow

Use the built-in player (template sample `#flow-player`). Markup:

```html
<div class="fill rv" style="--i:2">
  <div class="player" data-player data-interval="1800" data-done="Complete flow: … Press Play to step through it.">
    <div class="player-bar">
      <button type="button" class="iconbtn" data-act="toggle" aria-pressed="false"><svg …play…/><span>Play</span></button>
      <button type="button" class="iconbtn" data-act="replay"><svg …replay…/><span>Replay</span></button>
      <div class="player-dots" aria-hidden="true"></div>
      <p class="player-cap" aria-live="polite"></p>
    </div>
    <div class="dia-wrap"><svg class="dia" viewBox="…" role="img" aria-label="…">
      <g data-step="1" data-cap="What happens in step 1.">…tile, connector into it, pin…</g>
      <g data-step="2" data-cap="…">…</g>
    </svg></div>
  </div>
</div>
```

Behaviour (built into the engine): the **complete static flow shows by default**; Play
dims all steps and lights them one by one with a synchronised caption and dots; Pause
holds; Replay restarts; leaving the slide stops playback and restores the complete view;
reduced-motion users still get stepwise captions without movement effects.

Truth rules for workflows:
- Animate the approved flow; never invent, drop or reorder stages to make the motion nicer.
- One explicit step model drives captions, highlights, pins and dots, so they cannot drift.
- Parallel lanes only for genuinely parallel work; decision branches show their conditions;
  retries, holds and rejected paths are distinct; human approval gates are explicit and
  never animated past as if automatic.
- Label simulations as illustrative, not a live scan or deployment.
- A software-factory metaphor (requirements in → workstations → several apps out) must keep
  platform pipelines and generated-application pipelines separate when the source has both.
- Keep GitHub Actions as GitHub Actions and Azure Pipelines as Azure Pipelines.

## 5. Walkthrough variants

| Variant | Useful structure |
|---------|------------------|
| Deployment guide | Source → prerequisites → configuration → reviewed plan → deployment → verification and handoff. Real commands and expected outcomes only to the depth requested. |
| Configuration explanation | Group values by scope and consumer (platform, application, identity, environment). Separate variables from secrets; say where each value comes from. |
| Source-code tour | Trace one real request from entry point through actual modules, services and state to the output, with exact file and symbol names and short excerpts. |
| Meeting or session guide | The audience's main questions, the recommended topology, and the relevant choices compared, in public-facing wording. |
| Transformation story | Current versus target behaviour, then the changed components. Real authorised screenshots only; label reconstructions. |

For a high-level guide keep each stage to one or two sentences and link to detailed
runbooks; required stop conditions and approvals stay visible even when simplified.
Researching or depicting a workflow never authorises running it: do not deploy, change
cloud resources, credentials, repositories or pipelines for an artifact-only request.
