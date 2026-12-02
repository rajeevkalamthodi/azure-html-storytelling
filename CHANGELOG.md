# Changelog

All notable changes to the `html-storytelling` skill. Versions match `plugin.json`.

## 1.3.0 - 2026-12-01

- Deck intents as a first-class choice, separate from format modes: Briefing (default),
  Pitch, Innovation, Industry, Decision brief, Technical deep-dive, Demo walkthrough,
  Discovery or workshop, and Hybrid. Each has its narrative arc, slide sequence and
  framing to avoid; the agent asks only when the intent is unclear.
- Innovation decks never include an ask, honest-limits, honest-assessment or blockers
  slide; Concept, Live today and Preview labels stay quiet and inline.
- `check_deck.py` reads `data-intent` (or `--intent`) and lints banned framing per
  intent, with per-slide overrides for hybrids; `tools/validate_skill.py` covers it.
- Ten acceptance cases for intent selection, hybrids and explicit overrides.

## 1.2.0 - 2026-11-13

- Nineteen additional official Octicon mappings for ownership, identity, review,
  dependencies, hosting and operations, with the existing offline sprite and MIT notice.
- GitHub-specific original cover and section compositions informed by the Brand
  Toolkit; Primer remains the functional UI authority and Azure stays the default.
- GitHub Well-Architected authoring guidance for all five pillars, linking scenario
  recommendations to concrete controls, trade-offs and current product documentation.
- Three seven-slide GitHub examples: expanded delivery, hosted/self-hosted runners
  and Enterprise Cloud governance. Existing delivery anchors are preserved.
- A larger documentation gallery with real light/dark architecture screenshots.
  Generation, source-parity, icon-provenance and brand/page-mode checks cover every example.

## 1.1.0 - 2026-11-08

- Opt-in GitHub storytelling profile in the shared template: Primer semantic light
  and dark tokens, offline system-font roles, Octicons toolbar controls and
  `data-brand="github"` / `?brand=github` selection. Azure Daylight stays the default.
- GitHub build-story starter and offline example with workflow sequencing, correct
  repository/runner boundaries, deployment rule caveats and GitHub Docs sources.
- Reusable `gh-*` Octicons, logo/trademark guidance, brand routing and GitHub-specific
  architecture/evidence instructions in the installed skill.
- Primer-led reusable `github-DESIGN.md`, informed by the Constellation example.
  Supported React interactions use Primer React; standalone exports retain native
  HTML adapters. Pinned Primer tokens include source integrity and an embedded MIT notice.
- Example rebuild and repository validation cover both Azure and GitHub outputs;
  acceptance cases cover brand precedence, mixed hosting and one-page GitHub stories.

## 1.0.0 — 2026-10-28

First shared release.

- **Azure Daylight design system**: colour tokens with light and dark themes, an offline
  type system (Segoe UI Variable, Bahnschrift, Cascadia Mono, Sitka), signature motifs,
  restrained motion and anti-generic rules.
- **Deck engine** in one template: 16:9 stage scaling, chapters and progress, slide menu,
  keyboard and touch navigation, deep links, full screen, print to PDF, one-page mode and
  an animated-workflow player.
- **13 sample slide patterns**, including a resource-level hub-and-spoke architecture and
  title-visual recipes (orbit, gate, layer stack, signal mesh, track).
- **Official icon builder** for the Azure, Microsoft Entra, Power Platform and Microsoft
  Fabric icon packs, Fluent UI System Icons and GitHub Octicons: download once, sanitise,
  prefix IDs, inline as a sprite.
- **Quality gates**: a static check (structure, icons, offline, emoji, sources, density,
  privacy, links) and a browser check (overflow, overlaps, label spills, line crossings,
  empty bands, phone legibility, navigation, players, print).
- **Reference guides** for design, slide patterns, architecture diagrams, icons, evidence,
  story modes, QA and acceptance cases.
