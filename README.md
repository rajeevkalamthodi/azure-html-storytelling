# HTML Storytelling for Azure and GitHub

**Turn any topic into a polished, single-file HTML presentation with Azure or GitHub
styling, architecture diagrams, official icons and sources for every claim.**

`html-storytelling` is an agent skill for GitHub Copilot and Claude. Ask for a
presentation and the agent researches, storyboards, builds, checks and delivers one
offline `.html` deck. You don't need to write a style prompt.

**Azure Daylight remains the default.** Ask for GitHub branding to opt into Primer
semantic styles, Octicons and GitHub-specific build stories. Both profiles support
light and dark mode; changing the theme does not change the brand.

## Choose your story path

Separate content, icons and architecture guidance; shared navigation, offline export
and quality checks. Both sets of examples are available side by side.

| Azure Daylight (default) | GitHub / Primer (opt-in) |
|-------------------------|-------------------------|
| **[Explore the Azure story path](docs/azure-examples.md)** | **[Explore the GitHub story path](docs/github-examples.md)** |
| [![Azure title slide introducing governed AI agents](docs/images/preview-title.png)](docs/azure-examples.md) | [![GitHub delivery cover with commit, pull request and deployment Octicons on an original square-based illustration](docs/images/preview-github-story.png)](docs/github-examples.md) |
| [Azure sample: 13 slides](examples/sample-deck.html) | [GitHub delivery story: 7 slides](examples/github-build-story.html) |

**Try either example:** GitHub shows the HTML source. Select **Download raw file**,
then open the saved `.html` in your browser. No server is needed, and the deck works
offline. Keys: ←/→ to move between slides, Home/End, M for the slide menu, F for full screen.

## Why use it

- **One request instead of a page of style instructions.** PowerPoint-style 16:9 slides,
  offline typography and subtle motion are built in. Keep Azure Daylight or request
  the Primer-led GitHub profile.
- **Architecture you can defend.** Azure diagrams show resource-level networks,
  identities and services with official Microsoft icons. GitHub diagrams use Octicons
  to distinguish repositories, workflow configuration, runner execution and deployment
  rules. Neither profile changes where the depicted resources actually run.
- **Recommendations with trade-offs.** GitHub stories use the GitHub Well-Architected
  Framework to explain design choices, not just draw product boxes.
- **Evidence for every claim.** Facts come from live official docs. GA and Preview
  labels are copied exactly from the source. Every slide has a source footer, and the
  deck ends with a dated references slide and a link check.
- **Checked before you see it.** A static gate and a real-browser gate catch overflowing
  text, overlapping labels, lines crossing icons, unbalanced slides, broken links,
  network dependencies and print problems.
- **Portable.** One self-contained HTML file: double-click to present, print to PDF,
  share by email. It works offline.

## What a deck looks like

These are browser renders of the generic repository examples, not GitHub product UI
or customer presentations.

### Azure Daylight

The original Azure screenshots are retained below, alongside the GitHub examples.
The [Azure gallery](docs/azure-examples.md) includes all four original captures at full
size: title, slide patterns, architecture and light/dark comparison.

The [Azure sample](examples/sample-deck.html) keeps all 13 slide patterns, including
the title visual, step-by-step workflow and resource-level architecture.

![Six Azure Daylight slide patterns from the Azure sample deck](docs/images/preview-patterns.png)

**Architecture, slide 8:** a private AI agent workload with hub-and-spoke networking
and Private Link. Open `sample-deck.html#reference-architecture` after downloading.

![Azure reference architecture with hub and spoke VNets, private endpoints and Microsoft Foundry services](docs/images/preview-architecture.png)

![Azure overview slide split between light and dark themes, showing five steps from landing zone to operations](docs/images/preview-themes.png)

### GitHub stories and architecture

Three seven-slide stories combine original covers, licensed Octicons and
Primer light/dark styling. Each already selects `data-brand="github"`.

| Story | What it explains |
|-------|------------------|
| [Software delivery](examples/github-build-story.html) | Workflow, review, build artifacts, deployment rules and configured cloud trust. |
| [Runner hosting](examples/github-runners-story.html) | GitHub-hosted vs self-hosted execution, the ARC option and operating responsibilities. |
| [Enterprise governance](examples/github-governance-story.html) | Enterprise/organization/repository ownership, identity models, rulesets and audit evidence. |

**Delivery architecture, slide 3:** separate repository configuration, runner execution,
workflow artifacts and the external application host. All three stories are illustrative
Enterprise Cloud designs, not claims about this repository's deployed infrastructure.

![GitHub delivery architecture separating repository configuration and workflow artifacts from hosted jobs and the external application host](docs/images/preview-github-architecture.png)

Open the downloaded file at `github-build-story.html#github-architecture` to jump
straight to this slide. Use `github-build-story.html?theme=dark#github-architecture`
for the same architecture in dark mode.

| Runner hosting: customer-managed ARC | Enterprise governance: ownership and access |
|-------------------------------------|--------------------------------------------|
| [![Self-hosted runner architecture showing GitHub Actions outside a customer-managed Kubernetes cluster containing ARC and ephemeral runners](docs/images/preview-github-runners.png)](docs/github-examples.md#runner-hosting) | [![Enterprise governance architecture with an external identity provider and separate enterprise, organization, team and repository boundaries](docs/images/preview-github-governance.png)](docs/github-examples.md#enterprise-governance) |

See the [full GitHub gallery](docs/github-examples.md) for larger light/dark architecture
screenshots, deep links, source guidance and the icon vocabulary.

**Dark mode:** the delivery cover uses the same content and Primer semantic roles as
the light preview above. The theme toggle works independently of the brand.

![GitHub delivery cover in dark mode, with commit, pull request and deployment glyphs and a green text-visual divider](docs/images/preview-github-dark.png)

## Install

Choose **one** method. If you install the same skill twice, the agent sees two copies.

### GitHub Copilot CLI (plugin)

```text
copilot plugin install rajeevkalamthodi/azure-html-storytelling
```

### Claude Code (plugin)

```text
/plugin marketplace add rajeevkalamthodi/azure-html-storytelling
/plugin install html-storytelling@azure-html-storytelling
```

### Copy the skill folder (any agent that reads skills)

| Scope | Destination |
|-------|-------------|
| Copilot, personal (all projects) | `~/.copilot/skills/html-storytelling/` |
| Claude Code, personal | `~/.claude/skills/html-storytelling/` |
| One repository, shared with its contributors | `.github/skills/html-storytelling/` |

```powershell
git clone https://github.com/rajeevkalamthodi/azure-html-storytelling.git
Copy-Item -Recurse -Force azure-html-storytelling/skills/html-storytelling "$HOME/.copilot/skills/"
```

```bash
git clone https://github.com/rajeevkalamthodi/azure-html-storytelling.git
mkdir -p ~/.copilot/skills && cp -R azure-html-storytelling/skills/html-storytelling ~/.copilot/skills/
```

### One-time setup

You need Python 3.9 or later and Microsoft Edge (used by the render check). Then run:

```text
pip install -r <skill-folder>/scripts/requirements.txt
```

Without Edge, run `python -m playwright install chromium` and pass `--browser chromium`
to `render_check.py`.

## Use it

Just ask. The skill triggers on requests like these:

- "Create a PowerPoint-style HTML presentation explaining *topic* to *audience*. Use
  resource-level architecture diagrams with official SVG icons and reference official docs."
- "Create a GitHub-themed HTML build story showing the repository, Actions workflow,
  runner and deployment environment, with official GitHub sources."
- "Create a GitHub-themed architecture story comparing runner hosting choices.
  Explain the GitHub Well-Architected recommendations and trade-offs."
- "A customer asked *question*. Answer it in a seven-slide deck, with evidence."
- "Turn these notes into a one-page visual explainer."
- "Animate this workflow step by step, and don't change the flow."
- "Keep slides 1, 4 and 9 in a new HTML file and add a slide that answers *question*."
- "Create an innovation deck: a day in the life of a nurse with AI agents."
- "Decision brief for the CIO: options, recommendation and consequences."

### Choose a deck intent

The intent is *why* the deck exists; the mode (deck, one page, animated workflow) is
*how* it is shown. Name the intent or let the agent infer it; it asks only when the
purpose is unclear.

| Intent | Focus | Closes with |
|--------|-------|-------------|
| Briefing (default) | Answer a question or explain a topic | Recommendation |
| Pitch | Generic business value and outcomes | The ask or next steps |
| Innovation | Vision and art of the possible, as a story or day in the life | An inspiring vision, never an ask, honest-limits or blockers slide |
| Industry | Sector shifts and comparable, sourced use cases | Relevance to the audience |
| Decision brief | One decision for an executive: options, recommendation, consequences | Approval and first step |
| Technical deep-dive | Architecture, security and data flows for a CIO or architects | Trade-offs and open questions |
| Demo walkthrough | The live scenario step by step, with presenter cues | Recap and fallback |
| Discovery or workshop | Problem framing and questions to explore together | Workshop outputs |
| Hybrid | A lead intent plus borrowed sections, such as Innovation + Industry | The lead intent's close |

The intent is saved as `data-intent` on the root element, and `check_deck.py` flags
framing the intent avoids. Arcs, slide sequences and rules are in
[Deck intents](skills/html-storytelling/references/DECK_INTENTS.md).

The agent saves the `.html` file and returns a link to it with a one-line QA summary.

## How it works

| Step | What happens | Where |
|------|--------------|-------|
| 1. Route | Choose a deck, one-page explainer, animated workflow or revision, the deck intent and the requested brand (Azure by default) | `SKILL.md`, `references/DECK_INTENTS.md` |
| 2. Research | Verify capabilities with official docs; use GitHub Well-Architected for design recommendations | `references/CONTENT_AND_EVIDENCE.md`, `references/GITHUB_WELL_ARCHITECTED.md` |
| 3. Storyboard | Plan one takeaway headline, pattern and set of sources per slide | `references/SLIDE_PATTERNS.md` |
| 4. Build | Compose slides from the shared template and the delivery, runner or governance starter | `assets/deck-template.html`, `assets/github-*-slides.html`, `assets/github-slides.html` |
| 5. Icons | Download official SVGs once, sanitise them and inline them as a sprite | `scripts/build_icon_sprite.py` |
| 6. Gates | Run the static and real-browser checks, then review the contact sheets | `scripts/check_deck.py`, `scripts/render_check.py` |
| 7. Deliver | Save one offline `.html` at the requested path | |

## GitHub branding and build stories

Ask: **"Create a GitHub-themed HTML story about our build pipeline, with architecture
diagrams and official GitHub sources."** The same installed skill selects the GitHub
profile; no second plugin is needed. It covers repository/workflow configuration,
runner hosting, deployment environment rules and actual application boundaries.

### Choose a profile

| Setting | How to use it |
|---------|---------------|
| Default Azure file | Use the shared template as supplied, with `data-brand="azure"` on the root HTML element. |
| Saved GitHub file | Set `data-brand="github"` on the root HTML element and adapt the [GitHub slide starter](skills/html-storytelling/assets/github-slides.html). The [worked example](examples/github-build-story.html) is already configured. |
| Temporary brand preview | Append `?brand=github` or `?brand=azure` to the local file URL. The query overrides the authored brand for that view, not the saved file. |
| Light or dark mode | Use the theme toggle, `?theme=light` or `?theme=dark`. Combine settings with `?brand=github&theme=dark`. |

A brand preview changes styling, **not** slides, icons or sources. It does not turn an
Azure architecture into a GitHub story. Brand selection is not remembered across files;
the root attribute travels with the offline deck.

**Primer is the design authority:** [Primer React](https://primer.style/product/getting-started/react/)
for supported React interactions, [Primer Primitives](https://github.com/primer/primitives)
for semantic tokens, and [Octicons](https://primer.style/octicons/) for interface icons.
The [Brand Toolkit](https://brand.github.com/) governs brand expression and logo use.
Project CSS only composes the README-driven page shell and content patterns Primer
does not provide.

Offline decks retain native HTML navigation adapters, not a React runtime. A pinned
Primer token snapshot and license are embedded in each file; system fonts work without
downloads. A reusable [GitHub DESIGN.md](skills/html-storytelling/assets/github-DESIGN.md),
informed by the Constellation example, is bundled for agents and project reuse.
Licensed Octicons represent concepts, not product logo lockups.
Logos/mascots are not bundled, and the independent theme does not imply endorsement.
Full selection, diagram, evidence and legal rules:
[GitHub profile](skills/html-storytelling/references/GITHUB_BRAND.md).

### GitHub Well-Architected recommendations

The [GitHub framework](https://learn.github.com/well-architected/) has five pillars:
**Productivity, Collaboration, Application Security, Governance and Architecture**.
The skill connects the relevant recommendations to the diagram's components,
configured controls and trade-offs. GitHub Docs still verifies capabilities and
availability; the framework is not a certification or compliance score.

See the [authoring guide](skills/html-storytelling/references/GITHUB_WELL_ARCHITECTED.md).
The expanded [icon vocabulary](skills/html-storytelling/references/OFFICIAL_ICONS.md#3-id-vocabulary)
covers ownership, review, dependencies, hosting and audit. Original cover artwork
follows the Toolkit's grid and text/visual separation; restricted spot artwork,
mascots and logo lockups are not bundled.

## The Azure Daylight design system

| Aspect | Choice |
|--------|--------|
| Colour | Cool paper `#f2f6fa`, ink `#0e1c2f`, the Azure `#0078d4` ramp and at most one accent; amber is reserved for warnings |
| Type | Segoe UI Variable Display/Text, Bahnschrift SemiCondensed labels, Cascadia Mono, Sitka for quotes; all offline, no web fonts |
| Motifs | Spectrum rule, blueprint registration mark, eyebrow rule, outline chapter numerals, diamond callouts, pinned flows, source footer |
| Motion | Staggered reveals, flowing connectors and a travelling track signal; all off under reduced motion |

The full specification is in [DESIGN_SYSTEM.md](skills/html-storytelling/references/DESIGN_SYSTEM.md).

## Repository layout

```text
plugin.json                     GitHub Copilot CLI plugin manifest
.claude-plugin/                 Claude Code plugin and marketplace manifests
skills/html-storytelling/       The skill (copy this folder to install it manually)
  SKILL.md                      Instructions the agent follows
  assets/                       Shared template, GitHub starter/design contract, icon map
  scripts/                      Icon builder, static gate, render gate
  references/                   Design, patterns, architecture, icons, evidence, modes, intents, QA
examples/sample-deck.html       The template built with official icons
examples/github-build-story.html GitHub-branded build and architecture story
examples/github-runners-story.html Hosted/self-hosted runner architecture story
examples/github-governance-story.html Enterprise ownership, policy and audit story
docs/github-examples.md          Detailed GitHub architecture gallery and source guide
docs/azure-examples.md           Original Azure screenshots and example walkthrough
docs/images/                    Azure and GitHub story/architecture screenshots
tools/                          Repository validation and example rebuild
```

## Icons and terms

This repository does not redistribute the icon packs. `build_icon_sprite.py` downloads
them from the official pages for [Azure](https://learn.microsoft.com/azure/architecture/icons/),
[Microsoft Entra](https://learn.microsoft.com/entra/architecture/architecture-icons),
[Power Platform](https://learn.microsoft.com/power-platform/guidance/icons) and
[Microsoft Fabric](https://learn.microsoft.com/fabric/fundamentals/icons). It then inlines
only the icons a deck uses.

Microsoft permits using these icons in architecture diagrams, training materials and
documentation. Don't crop, recolour or distort them, and don't use them to represent
non-Microsoft products. Microsoft Entra icons are not for marketing communications.
[Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) and
[GitHub Octicons](https://github.com/primer/octicons) are MIT-licensed. The example decks
and screenshots contain official icons for documentation purposes; Octicons are concept
glyphs, not permission to use GitHub product logos.

## Contributing

1. Edit skill files under `skills/html-storytelling/`; the main documentation and
   preview images live in `README.md` and `docs/images/`.
2. If you changed the template, a GitHub starter or icon map, run `python tools/build_example.py` (rebuilds all four examples).
3. Run `python tools/validate_skill.py` (CI runs it too), then run
   `python skills/html-storytelling/scripts/render_check.py examples/sample-deck.html --theme both --pdf`.
   Also render all three `examples/github-*-story.html` files with `--theme both --pdf`
   when changing shared styles or the GitHub profile (pass each filename separately).
   `python tools/check_brand_profiles.py` checks brand precedence, semantic control
   states, focus, fullscreen, contrast, shared-pattern layout, offline page mode and licenses.
   `python tools/sync_primer_tokens.py --check` verifies the embedded token snapshot.
   To refresh from the pinned source archive, use `npm pack @primer/primitives@11.10.0 --ignore-scripts`
   and `python tools/sync_primer_tokens.py --archive <downloaded.tgz>`, then rebuild
   all examples. The updater verifies archive integrity and includes the MIT notice.
4. Add an acceptance case for any new behaviour to `references/ACCEPTANCE_CASES.md`. Then
   bump the version in `plugin.json`, `.claude-plugin/plugin.json`,
   `.claude-plugin/marketplace.json` and `CHANGELOG.md`.

### Refresh documentation screenshots

Use the generic decks in `examples/`, never local customer presentations. The GitHub
previews above are unedited 1600-by-900 browser captures. From the repository root:

```powershell
python skills\html-storytelling\scripts\render_check.py examples\github-build-story.html --sizes 1600x900 --slides github-delivery,github-architecture --theme both
Copy-Item examples\github-build-story-qa\light-1600x900\01-github-delivery.png docs\images\preview-github-story.png
Copy-Item examples\github-build-story-qa\light-1600x900\03-github-architecture.png docs\images\preview-github-architecture.png
Copy-Item examples\github-build-story-qa\dark-1600x900\01-github-delivery.png docs\images\preview-github-dark.png
```

Review the captures before replacing them. The `*-qa/` output stays Git-ignored; commit
only the selected documentation images. Run `python tools/validate_skill.py` after
editing documentation to check relative links, image paths and Markdown anchors.
The [gallery](docs/github-examples.md#refresh-the-runner-and-governance-images)
includes the runner/governance screenshot commands.
