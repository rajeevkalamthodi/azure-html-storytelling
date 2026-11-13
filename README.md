# Azure HTML Storytelling

**Turn any topic into a polished, single-file HTML presentation in a signature Azure
style, with resource-level architecture diagrams built from official Microsoft icons and
every claim backed by official documentation.**

`html-storytelling` is an agent skill for GitHub Copilot and Claude. Ask for a
presentation and the agent researches, storyboards, builds, checks and delivers one
offline `.html` deck. You don't need to write a style prompt.

**GitHub-centric builds now have an opt-in path:** Primer semantic light/dark styles,
Octicons and GitHub-specific architecture/storytelling guidance.
Azure Daylight remains the default.

![Title slide of the sample deck](docs/images/preview-title.png)

## Why use it

- **One request instead of a page of style instructions.** PowerPoint-style 16:9 slides,
  an Azure-blue light theme, distinct typography, an original SVG title visual and subtle
  motion are built in.
- **Architecture you can defend.** Resource-level diagrams show subscriptions, hub and
  spoke VNets, subnets, private endpoints, NSGs, DNS and identities. They are drawn with
  official Azure, Entra, Power Platform and Fabric icons.
- **Evidence for every claim.** Facts come from live official docs. GA and Preview
  labels are copied exactly from the source. Every slide has a source footer, and the
  deck ends with a dated references slide and a link check.
- **Checked before you see it.** A static gate and a real-browser gate catch overflowing
  text, overlapping labels, lines crossing icons, unbalanced slides, broken links,
  network dependencies and print problems.
- **Portable.** One self-contained HTML file: double-click to present, print to PDF,
  share by email. It works offline.

## What a deck looks like

![Six slide patterns from the sample deck](docs/images/preview-patterns.png)

![Resource-level reference architecture](docs/images/preview-architecture.png)

![The same slide in the light and dark themes](docs/images/preview-themes.png)

To click through all 13 slide patterns, download
[`examples/sample-deck.html`](examples/sample-deck.html) and open it in a browser.
Keys: ←/→ to move between slides, Home/End, M for the slide menu, F for full screen.

## Install

Choose **one** method. If you install the same skill twice, the agent sees two copies.

### GitHub Copilot CLI (plugin)

```text
copilot plugin install VeVarunSharma/azure-html-storytelling
```

### Claude Code (plugin)

```text
/plugin marketplace add VeVarunSharma/azure-html-storytelling
/plugin install html-storytelling@azure-html-storytelling
```

### Copy the skill folder (any agent that reads skills)

| Scope | Destination |
|-------|-------------|
| Copilot, personal (all projects) | `~/.copilot/skills/html-storytelling/` |
| Claude Code, personal | `~/.claude/skills/html-storytelling/` |
| One repository, shared with its contributors | `.github/skills/html-storytelling/` |

```powershell
git clone https://github.com/VeVarunSharma/azure-html-storytelling.git
Copy-Item -Recurse -Force azure-html-storytelling/skills/html-storytelling "$HOME/.copilot/skills/"
```

```bash
git clone https://github.com/VeVarunSharma/azure-html-storytelling.git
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
- "A customer asked *question*. Answer it in a seven-slide deck, with evidence."
- "Turn these notes into a one-page visual explainer."
- "Animate this workflow step by step, and don't change the flow."
- "Keep slides 1, 4 and 9 in a new HTML file and add a slide that answers *question*."

The agent saves the `.html` file and returns a link to it with a one-line QA summary.

## How it works

| Step | What happens | Where |
|------|--------------|-------|
| 1. Route | Decide between a deck, a one-page explainer, an animated workflow or a revision | `SKILL.md` |
| 2. Research | Fetch live official docs and build a fact table with each status and date | `references/CONTENT_AND_EVIDENCE.md` |
| 3. Storyboard | Plan one takeaway headline, pattern and set of sources per slide | `references/SLIDE_PATTERNS.md` |
| 4. Build | Compose slides from the template's design system | `assets/deck-template.html` |
| 5. Icons | Download official SVGs once, sanitise them and inline them as a sprite | `scripts/build_icon_sprite.py` |
| 6. Gates | Run the static and real-browser checks, then review the contact sheets | `scripts/check_deck.py`, `scripts/render_check.py` |
| 7. Deliver | Save one offline `.html` at the requested path | |

## GitHub branding and build stories

Ask: **"Create a GitHub-themed HTML story about our build pipeline, with architecture
diagrams and official GitHub sources."** The same installed skill selects the GitHub
profile; no second plugin is needed. It covers repository/workflow configuration,
runner hosting, deployment environment rules and actual application boundaries.

Open [`examples/github-build-story.html`](examples/github-build-story.html) for a
four-slide worked example. For direct template use, set `data-brand="github"` on the
root HTML element and adapt `assets/github-slides.html`. `?brand=github` previews the
look of any deck; it does not convert its content. The existing theme toggle or
`?theme=dark` switches light/dark independently.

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
  assets/                       Deck template (design system and engine), icon map
  scripts/                      Icon builder, static gate, render gate
  references/                   Design, patterns, architecture, icons, evidence, modes, QA
examples/sample-deck.html       The template built with official icons
examples/github-build-story.html GitHub-branded build and architecture story
docs/images/                    README screenshots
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
[GitHub Octicons](https://github.com/primer/octicons) are MIT-licensed. The example deck and
screenshots contain official icons for documentation purposes.

## Contributing

1. Edit files under `skills/html-storytelling/`.
2. If you changed the template, GitHub starter or icon map, run `python tools/build_example.py` (rebuilds both examples).
3. Run `python tools/validate_skill.py` (CI runs it too), then run
   `python skills/html-storytelling/scripts/render_check.py examples/sample-deck.html --theme both --pdf`.
   Also render `examples/github-build-story.html` with `--theme both --pdf` when changing
   shared styles or the GitHub profile.
   `python tools/check_brand_profiles.py` checks brand precedence, semantic control
   states, focus, fullscreen, contrast, shared-pattern layout, offline page mode and licenses.
   `python tools/sync_primer_tokens.py --check` verifies the embedded token snapshot.
   To refresh from the pinned source archive, use `npm pack @primer/primitives@11.10.0 --ignore-scripts`
   and `python tools/sync_primer_tokens.py --archive <downloaded.tgz>`, then rebuild
   both examples. The updater verifies archive integrity and includes the MIT notice.
4. Add an acceptance case for any new behaviour to `references/ACCEPTANCE_CASES.md`. Then
   bump the version in `plugin.json`, `.claude-plugin/plugin.json`,
   `.claude-plugin/marketplace.json` and `CHANGELOG.md`.
