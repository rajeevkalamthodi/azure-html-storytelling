# Deck Intents

The **intent** is why the deck exists: what the audience should feel, decide or do when it
ends. It is separate from the **format mode** ([Story modes](STORY_MODES.md): slide deck,
one-page explainer, animated workflow, walkthrough). Any intent can use any mode, and the
design system, evidence rules and QA gates are the same for all of them. The intent
changes the narrative arc, the slide sequence and the framing the deck must avoid.

## Contents
1. [Choosing an intent](#1-choosing-an-intent)
2. [Recording the intent](#2-recording-the-intent)
3. [Intent catalogue](#3-intent-catalogue)
4. [Hybrid decks](#4-hybrid-decks)
5. [Quiet status labels](#5-quiet-status-labels)
6. [Intent lint](#6-intent-lint)

## 1. Choosing an intent

Infer the intent from the user's words, audience and supplied material. Ask only when it
is genuinely unclear, and then ask once, with one structured question listing the options
below (default to the best guess). Never run a questionnaire.

| Signals in the request | Intent | `data-intent` |
|------------------------|--------|---------------|
| Answer a question, explain a topic, briefing, learning deck, no persuasion signal | Briefing (default) | `briefing` |
| Pitch, business case, value, outcomes, "win", sponsor, "what we want from them" | Pitch | `pitch` |
| Vision, art of the possible, inspire, future state, "day in the life", innovation session | Innovation | `innovation` |
| Industry, "companies like us", peers, comparable use cases, sector trends | Industry | `industry` |
| Decision maker, executive, "one decision", options, approve, go/no-go | Decision brief | `decision` |
| CIO, architects, deep dive, security review, data flows, integration design | Technical deep-dive | `technical` |
| Demo, live scenario, click-through, presenter cues, run of show | Demo walkthrough | `demo` |
| Workshop, discovery, envisioning, framing, "questions to explore together" | Discovery or workshop | `discovery` |
| Two or more of the above ("inspire them, then show peers") | Hybrid | lead first, e.g. `innovation industry` |

The intent is unclear when the deck is for an external audience and the request has
no purpose signal ("make a deck about agents for the customer"), or when signals
conflict ("inspire them and get budget approval"). It is not unclear merely because the
user did not name a type: an architecture review is `technical`, a customer's question
is `briefing`. In autopilot or when the user declines to answer, choose the best guess,
state it in the hand-off and continue.

## 2. Recording the intent

Put the intent on the root element next to the brand and mode, and keep it in the
storyboard header:

```html
<html lang="en" data-brand="azure" data-intent="innovation" …>
```

- Single intent: one id. Hybrid: space-separated ids, **lead intent first**
  (`data-intent="pitch industry"`).
- A slide or chapter that borrows a secondary intent's section may carry its own
  `data-intent` on the `<section class="slide">`; that slide is linted with that intent.
- `check_deck.py` reads the attribute (or `--intent`) and applies the
  [intent lint](#6-intent-lint). An unknown id is an error.

## 3. Intent catalogue

Each type keeps the shared rules: takeaway headlines, official sources, customer-safe
wording, visuals over prose. Slide counts are typical for 30–45 minutes; scale them.
The arcs replace the default arc in
[Content and evidence § 1](CONTENT_AND_EVIDENCE.md#1-story-arc) when an intent is set.

### Briefing (default)

- **Arc:** question → whole picture → explanation by theme → recommendation.
- **Sequence:** follow the default arc in Content and evidence § 1 (title, big picture,
  chapters, architecture, decision support, recommendation and next steps, references).
- **Avoid:** persuasion devices the brief did not ask for; vision montages.

### Pitch

- **Arc:** their world today → the cost of standing still → the outcome → how it works
  (lightly) → proof → the ask.
- **Sequence (8–12):** title → outcome headline (the whole value on one slide) → current
  state and its business cost → three outcomes with measurable signals → how it works at
  a glance (one simple diagram, not resource level) → proof points or comparable
  outcomes (sourced) → plan or phases → **the ask / next steps** (decision, owner, date
  placeholder chosen by the user) → references.
- **Must include:** a closing ask or next-steps slide (id or title containing "ask" or
  "next step").
- **Avoid:** resource-level detail in the main flow (move to an appendix), feature
  inventories, generic hype, "honest truth" / "brutal truth" confessional framing,
  invented ROI or customer numbers.

### Innovation

- **Arc:** a person's day today → a moment that changes → the same day reimagined →
  what makes it possible → the bigger picture → an inspiring close.
- **Sequence (7–12):** title with a vision visual → the protagonist (an illustrative
  persona role, never a real person) and their current day → the turning point → the
  reimagined day as a timeline or animated `[data-player]` scene → "what makes it
  possible" (a calm capability map with quiet labels) → the wider ripple (team,
  organisation, customers) → a closing vision slide that restates the future in one line.
- **Avoid entirely:** an ask, "the ask", next steps, call to action, decision needed,
  pricing or licensing, honest assessment, "honest truth", honest limits, limitations,
  caveats, gaps, blockers, risks, readiness scores, "what it can't do" or any disclaimer
  slide. These belong to a later conversation. No `.callout.warn` boxes; status and
  concept labels stay quiet and inline ([§ 5](#5-quiet-status-labels)).
- **Still true:** capabilities shown as available today must be sourced; future or
  composed experiences carry a quiet "Concept" label. Inspiration never invents
  product capabilities.

### Industry

- **Arc:** what is changing in the sector → where peers apply it → patterns that repeat →
  what it could mean here.
- **Sequence (8–12):** title → sector shifts (2–4, sourced) → use-case landscape (a grid
  of comparable use cases by value stream) → 2–4 comparative use cases, each with
  challenge → approach → published outcome and its official source → a comparison table
  of the common patterns → relevance map for this audience → references.
- **Must include:** comparative use cases from public, official sources (Microsoft
  customer stories, GitHub customer stories, official case studies). Name a company only
  when the public source names it; otherwise describe the pattern.
- **Avoid:** anonymous unverifiable claims ("a leading bank saw 40%"), invented or
  private customer names and numbers, competitor disparagement, and the audience's own
  organisation presented as a case study.

### Decision brief

- **Arc:** the decision → why now → options → recommendation → consequences.
- **Sequence (4–7):** title that states the decision as a question → context and the
  deadline or trigger → 2–4 options compared on the same criteria (table) → the
  recommendation with its rationale → consequences of each choice, including not
  deciding → what approval unlocks (owner, first step) → references.
- **Must include:** exactly one decision, at least two options, an explicit
  recommendation and stated consequences.
- **Avoid:** more than one decision, vision montages, "art of the possible", feature
  tours, unexplained jargon and burying the recommendation after the appendix.

### Technical deep-dive

- **Arc:** requirements and constraints → reference architecture → flows → controls →
  operations → decisions and trade-offs.
- **Sequence (10–20):** title → requirements and non-functional constraints → resource-level
  reference architecture ([Architecture diagrams](ARCHITECTURE_DIAGRAMS.md)) → identity
  and access → network and data flows (numbered pins, one flow per slide) → security
  controls and threat boundaries → data residency, retention and protection →
  operations, monitoring and resilience → design decisions and trade-offs → open
  questions → references.
- **Must include:** at least one resource-level architecture diagram and the data flow
  with its trust boundaries.
- **Avoid:** marketing language, outcome claims without a mechanism, unlabelled Preview
  features and "it just works" hand-waving.

### Demo walkthrough

- **Arc:** setting → the scenario → each step live → what just happened → recap.
- **Sequence (6–14):** title → scenario and persona (illustrative) → environment and
  prerequisites (what is real, simulated or recorded) → one slide per demo step with the
  screen to show, the expected result and a presenter cue → "what just happened" (the
  architecture behind the steps, with numbered pins matching the steps) → recap → a
  fallback slide (recorded or static view if the live demo fails) → references.
- **Presenter cues:** a short visible line per step, `<div class="callout cue"><b>Cue</b>
  Open the approval and point at the policy result.</div>`, ≤ 15 words, imperative. Cues
  are the only sanctioned presenter text; no paragraphs of speaker notes.
- **Must include:** a cue on every step slide and an honest environment label (live,
  simulated or recorded) on the scenario slide.
- **Avoid:** scripted patter ("as you can see", "simply click", "magic"), claims that a
  simulation is a live system, real customer data or credentials on screen.

### Discovery or workshop

- **Arc:** why we are here → what we know → the questions → how we will explore them →
  what we will produce together.
- **Sequence (6–12):** title → goals and agenda for the session → current-state map (what
  we know, labelled assumptions) → problem framing (the "how might we" statements) →
  3–6 question slides, one theme each, with prompts → prioritisation canvas (value ×
  feasibility grid, empty or seeded) → outputs and follow-up format → references.
- **Must include:** at least three question headlines (ending with "?") or prompts the
  room answers.
- **Avoid:** pre-decided answers ("our recommendation", "the solution is"), an ask,
  pricing and closing a deal; the room owns the conclusions.

## 4. Hybrid decks

A Hybrid combines two or three intents. It is not a concatenation of full decks.

1. **Pick a lead intent.** It owns the opening, the tone, the close and the guardrails
   for the whole deck. List it first in `data-intent`.
2. **Borrow sections, not arcs.** Each secondary intent contributes its signature
   section(s) at the point in the lead arc where they serve the story, for example:
   - Innovation lead + Industry: day-in-the-life story, then "peers already doing parts
     of this" (comparative use cases), then the closing vision.
   - Pitch lead + Industry: outcome → comparable use cases as proof → the ask.
   - Pitch lead + Innovation chapter: a short day-in-the-life chapter before the value
     slides; the ask stays in the Pitch close.
   - Technical lead + Demo: architecture, then the demo steps with cues, then trade-offs.
   - Discovery lead + Industry: peer patterns as provocations before the question slides.
3. **Guardrails follow the slide.** Slides inherit the lead's guardrails; a borrowed
   slide that sets its own `data-intent` uses that intent's guardrails instead. Never mix
   an ask into an Innovation-led deck: the lead's avoid list wins, so a Pitch section
   inside an Innovation-led hybrid contributes outcomes, not an ask.
4. **One close.** The deck ends with the lead intent's close (vision, ask, recommendation,
   outputs) followed by references.
5. **Size.** Keep the lead's slide range plus at most a third more.

Record the hybrid in the storyboard header (`Intent: innovation (lead) + industry`) and
tag each storyboard row with the intent it serves.

## 5. Quiet status labels

Evidence status is always shown, but its weight matches the intent.

| Intent | How labels appear |
|--------|-------------------|
| Innovation, Pitch | Inline `.tag` in the card head or after the item: `<span class="tag">Concept</span>`, `<span class="tag">Live today</span>`, `<span class="tag pv">Preview</span>`. No `.callout.warn`, no disclaimer slide, no "limitations" section. |
| Briefing, Industry, Decision, Technical, Demo, Discovery | Normal evidence rules: tags plus a one-line `.callout.warn` on the slide that makes a conflicting or cautious claim. |

"Concept" marks an illustrative composition of real capabilities; "Live today" marks a
capability the sources document as available. Preview stays `.tag.pv` everywhere.

## 6. Intent lint

`check_deck.py` applies these checks to each slide's visible text, headline (`data-title`)
and id, using the slide's own `data-intent` or else the lead intent:

| Intent | ERROR: banned framing | WARN: missing structure |
|--------|-----------------------|-------------------------|
| `innovation` | the/our ask, next steps, call to action, decision needed, honest/honestly (assessment, truth, limits), limitation(s), caveat(s), blocker(s), risks and mitigations, key risks, known gaps, what it can't do, pricing, licensing, readiness score; any `.callout.warn` | — |
| `pitch` | honest/brutal truth, to be honest | no slide whose id or title names the ask or next steps |
| `industry` | anonymous peer claims ("a leading/major/top/large bank saw …") | fewer than two sourced slides naming a use case, customer story or case study |
| `decision` | art of the possible, imagine a world, journey | no slide whose id or title names options; none naming the recommendation |
| `technical` | game-changing, magic, just works, art of the possible | no `svg.dia` diagram in the deck |
| `demo` | as you can see, simply click, magic | step slides (id or title with "step") without a `.cue`; no live/simulated/recorded label |
| `discovery` | our recommendation, we recommend, the solution is, the/our ask | fewer than three headlines ending with "?" |
| `briefing` | — | — |

Only text the audience sees is checked (source footers, scripts and `aria-hidden`
content are skipped), plus each slide's id and `data-title`.

Fix an ERROR by reframing, not by misspelling the phrase. If the user explicitly asks
for a banned element (for example an ask in an Innovation deck), follow the request: set
that slide's `data-intent` to the intent that allows it (`pitch`) and mention the
choice in the hand-off.
