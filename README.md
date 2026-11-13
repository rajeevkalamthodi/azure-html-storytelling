# HTML Storytelling for Azure and GitHub

**Turn any topic into a polished, single-file HTML presentation with Azure or GitHub
styling, architecture diagrams, official icons and sources for every claim.**

`html-storytelling` is an agent skill for GitHub Copilot and Claude. Ask for a
presentation and the agent researches, storyboards, builds, checks and delivers one
offline `.html` deck. You don't need to write a style prompt.

**Azure Daylight remains the default.** Ask for GitHub branding to opt into Primer
semantic styles, Octicons and GitHub-specific build stories. Both profiles support
light and dark mode; changing the theme does not change the brand.

| Azure Daylight (default) | GitHub / Primer (opt-in) |
|-------------------------|-------------------------|
| [![Azure title slide introducing governed AI agents](docs/images/preview-title.png)](examples/sample-deck.html) | [![GitHub build story showing repository, workflow, job and runner in light mode](docs/images/preview-github-story.png)](examples/github-build-story.html) |
| [Azure sample: 13 slides](examples/sample-deck.html) | [GitHub build story: 4 slides](examples/github-build-story.html) |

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

### GitHub build story and architecture

The [GitHub example](examples/github-build-story.html) walks through a repository
event, workflow, job and runner, then explains hosting boundaries, environment rules
and official sources. It already has `data-brand="github"` set.

**Architecture, slide 2:** repository and workflow configuration sit inside the
organization boundary; the build job executes on a separate GitHub-hosted runner.
This is an illustrative design, not a claim that this repository implements that flow.

![GitHub architecture separating organization, repository and workflow configuration from the hosted runner and build job](docs/images/preview-github-architecture.png)

Open the downloaded file at `github-build-story.html#github-architecture` to jump
straight to this slide. Use `github-build-story.html?theme=dark#github-architecture`
for the same architecture in dark mode.

**Dark mode:** the opening build story uses the same content and Primer semantic
roles as the light preview above. The theme toggle works independently of the brand.

![GitHub build story in dark mode, with the same repository, workflow, job and runner sequence](docs/images/preview-github-dark.png)

### Azure Daylight

The [Azure sample](examples/sample-deck.html) keeps all 13 slide patterns, including
the title visual, step-by-step workflow and resource-level architecture.

![Six Azure Daylight slide patterns from the Azure sample deck](docs/images/preview-patterns.png)

**Architecture, slide 8:** a private AI agent workload with hub-and-spoke networking
and Private Link. Open `sample-deck.html#reference-architecture` after downloading.

![Azure reference architecture with hub and spoke VNets, private endpoints and Microsoft Foundry services](docs/images/preview-architecture.png)

![Azure overview slide split between light and dark themes, showing five steps from landing zone to operations](docs/images/preview-themes.png)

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
- "Create a GitHub-themed HTML build story showing the repository, Actions workflow,
  runner and deployment environment, with official GitHub sources."
- "A customer asked *question*. Answer it in a seven-slide deck, with evidence."
- "Turn these notes into a one-page visual explainer."
- "Animate this workflow step by step, and don't change the flow."
- "Keep slides 1, 4 and 9 in a new HTML file and add a slide that answers *question*."

The agent saves the `.html` file and returns a link to it with a one-line QA summary.

## How it works

| Step | What happens | Where |
|------|--------------|-------|
| 1. Route | Choose a deck, one-page explainer, animated workflow or revision, and the requested brand (Azure by default) | `SKILL.md` |
| 2. Research | Fetch live official docs and build a fact table with each status and date | `references/CONTENT_AND_EVIDENCE.md` |
| 3. Storyboard | Plan one takeaway headline, pattern and set of sources per slide | `references/SLIDE_PATTERNS.md` |
| 4. Build | Compose slides from the shared template; use the GitHub content starter for GitHub stories | `assets/deck-template.html`, `assets/github-slides.html` |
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
  references/                   Design, patterns, architecture, icons, evidence, modes, QA
examples/sample-deck.html       The template built with official icons
examples/github-build-story.html GitHub-branded build and architecture story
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

### Refresh documentation screenshots

Use the generic decks in `examples/`, never local customer presentations. The GitHub
previews above are unedited 1600-by-900 browser captures. From the repository root:

```powershell
python skills\html-storytelling\scripts\render_check.py examples\github-build-story.html --sizes 1600x900 --slides github-build,github-architecture --theme both
Copy-Item examples\github-build-story-qa\light-1600x900\01-github-build.png docs\images\preview-github-story.png
Copy-Item examples\github-build-story-qa\light-1600x900\02-github-architecture.png docs\images\preview-github-architecture.png
Copy-Item examples\github-build-story-qa\dark-1600x900\01-github-build.png docs\images\preview-github-dark.png
```

Review the captures before replacing them. The `*-qa/` output stays Git-ignored; commit
only the selected documentation images. Run `python tools/validate_skill.py` after
editing documentation to check relative links, image paths and Markdown anchors.
