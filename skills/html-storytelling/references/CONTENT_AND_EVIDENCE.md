# Content and Evidence

How to turn a request into a crisp, story-shaped deck whose every claim can be traced
to an official source. Visual polish never compensates for a wrong or unsourced claim.

## Contents
1. [Story arc](#1-story-arc)
2. [Writing on slides](#2-writing-on-slides)
3. [Evidence standard](#3-evidence-standard)
4. [Research workflow](#4-research-workflow)
5. [Customer-safe content](#5-customer-safe-content)
6. [Storyboard format](#6-storyboard-format)

## 1. Story arc

Default arc for a customer briefing, the `briefing` intent (adapt to the brief; do not
manufacture sections). Other intents (pitch, innovation, industry, decision, technical,
demo, discovery, hybrid) replace this arc with their own sequence and avoid list in
[Deck intents](DECK_INTENTS.md#3-intent-catalogue):

1. **Opening** — title with original art; "the whole story on one page" (track or overview diagram).
2. **The question** — the customer's question or current state, in their words (no names).
3. **Chapters** — one per theme, each opened by a chapter slide, ordered like the overview
   (for platform topics: Foundations → Build → Connect → Govern → Operate → Cost).
4. **Architecture** — resource-level reference architecture for the recommended design.
5. **Decision support** — comparison table or decision tree; trade-offs stated plainly.
6. **Recommendation and next steps** — phased plan, decisions needed, owners.
7. **References** — every source, grouped by chapter, with the verification date.

Sizing: 8–15 slides for a 30–45 minute briefing; up to ~60 when the user asks for a
complete learning deck. When the user supplies a list of questions, make sure each
question maps to at least one slide and say which.

Short decks (≤ 8 slides): skip chapter openers and use `data-chapter` only to group the
progress bar; keep title → big picture → 3–5 content slides → references, and fold the
recommendation or next step into the last content slide.

When merging or trimming an existing deck, keep its slide ids and order unless asked,
and place new answers next to the slides they relate to.

## 2. Writing on slides

- **Headline = the takeaway**, a sentence in sentence case: "API Management meters every
  model call", not "API Management".
- Eyebrow = `Chapter · topic`. Lede ≤ 2 sentences.
- Cards ≤ 18 words, steps one sentence, bullets ≤ 12 words, 3–5 bullets.
- Concrete nouns, product names, numbers with units. Active voice. "You/your" for the customer.
- Banned filler: revolutionary, seamless, unlock, empower, game-changer, cutting-edge,
  leverage (as a verb), robust, best-in-class, synergy.
- No speaker notes, no meeting chatter, no "as discussed".
- Spell out an acronym on first use per chapter (Private Link, UDR = user-defined route).

## 3. Evidence standard

| Rule | Detail |
|------|--------|
| Official sources only | learn.microsoft.com, azure.microsoft.com (incl. pricing), techcommunity.microsoft.com (Microsoft-authored), Microsoft blogs, github.com/microsoft · /Azure · /MicrosoftDocs, Microsoft Build/Ignite Book of News, the product's own docs for third parties. |
| GitHub-centric stories | docs.github.com for capabilities; github.blog/changelog for dated releases; official product repositories for implementation facts. Brand Toolkit/Primer guide visual design, not capability claims. Show plan, repository visibility, runner and permission caveats where relevant. |
| GitHub recommendations | learn.github.com/well-architected for design principles, checklists and scenario trade-offs. Use the five GitHub pillars, not Azure's. Verify settings and entitlement details with GitHub Docs; never imply certification or invent an assessment score. |
| Fetch live | Documentation changes weekly. Fetch the page today; do not rely on memory or older decks. |
| Status exactly as shown | Tag what the page states, per feature and per region: `.tag.pv` for "(preview)", `.tag.no` for retiring or deprecated, `.tag.ga` only where a page explicitly says generally available (or the feature is announced GA in official "what's new" notes). Microsoft Learn normally labels previews and leaves released features unlabelled: an unlabelled feature gets **no** tag, never a guessed GA. |
| Date-stamp | Put "Verified against official documentation · <date>" on the references slide (`.stamp`) and the date in the title meta. |
| Footer per slide | `<div class="src"><b>Sources</b><a href="…">Exact page title</a> · …</div>` with 1–3 links that back that slide. |
| Numbers | Prices, limits, quotas and SLAs must come from the official page with its date; say "as of <date>" and link the pricing calculator for estimates. Never invent figures. |
| Unknowns | If the docs do not answer it, say so on the slide ("Not documented as of <date>") rather than guessing. |
| Conflicts | If two official pages disagree (for example one labels a feature preview and another shows no label), state it **on the slide that makes the claim** in one short line (a `.callout.warn` or a clause in the lede), follow the more cautious reading (treat it as preview), and cite both pages in that slide's footer. |

Run `check_deck.py --links` before delivery: every link must resolve, and redirects to
archived or retired pages are flagged.

## 4. Research workflow

Research directly when the deck covers one or two product areas or roughly 15 facts or
fewer. Beyond that, research in parallel with bounded subagents (one per product area),
then merge. If you are yourself running as a subagent and cannot delegate, research
directly and keep the same fact table. Prompt template:

```text
Context: I am building a customer-facing presentation that answers: "<question, paraphrased, no names>".
Today's date is <YYYY-MM-DD>. Documentation changes often: fetch the live pages, do NOT rely on memory.
Bounded objective: VERIFY (or correct) these facts using OFFICIAL Microsoft sources only
(learn.microsoft.com preferred; Microsoft-authored techcommunity posts acceptable):
  1. <fact to verify>
  2. <fact to verify>
For EVERY fact return: verdict (confirmed / corrected / not documented), the exact wording,
GA vs Preview exactly as shown, region or SKU caveats, and the source URL with page title.
Flag anything uncertain. Do not write slides. Stop when all facts are answered.
```

Keep a small fact table in the session (fact → status → URL → date) and build slides
only from it. Read supplied files (PDF, PPTX, transcripts, screenshots) first, but treat
them as leads to verify, not as sources to quote.

## 5. Customer-safe content

- No individual names, e-mail addresses, internal aliases or meeting attendees.
- The customer's organisation name appears only when the user asks for a deck prepared
  for that customer; otherwise use a neutral audience or a fictitious name (Contoso,
  Fabrikam, Woodgrove Bank, Northwind Traders, Litware, Adventure Works, Tailspin Toys).
- No internal-only material: internal share links (SharePoint, Teams, Loop, Seismic),
  roadmap or NDA content, internal pricing, unreleased features, account data.
- Personas are roles ("Claims operations lead"), labelled "Illustrative persona".
- Screenshots only when the user supplied them and they contain no private data; label
  reconstructions as illustrative.
- Keep the subject even when removing provenance: a deck *about* Work IQ still discusses Work IQ.

## 6. Storyboard format

Before building, write a storyboard to the session files folder and check coverage:

```text
Intent: innovation (lead) + industry
| # | id | chapter | headline (takeaway) | pattern | visual / icons | sources | answers question # |
|---|----|---------|---------------------|---------|----------------|---------|--------------------|
| 1 | welcome | Opening | From first prompt to governed agents at scale | title + orbit | az-foundry, … | — | — |
| 2 | big-picture | Opening | Five moves take an idea to production | track | … | CAF landing zones | all |
```

Check: every requested topic and question has a row; every row has a pattern and a
source (or `data-nosource` with a reason); chapters follow the overview order; the rows
follow the intent's sequence and no row uses framing the intent avoids.
