# html-storytelling (Azure and GitHub decks)

Source and updates: https://github.com/VeVarunSharma/azure-html-storytelling

Based on [Rajeev Kalamthodi's Azure HTML Storytelling](https://github.com/rajeevkalamthodi/azure-html-storytelling).

A standalone agent skill that turns a topic, customer question or set of documents into a
polished, single-file HTML presentation: PowerPoint-style 16:9 slides, offline typography,
subtle animation, architecture diagrams with **official** icons, and a source on every
slide. Azure Daylight is the default, with Azure-blue styling and Microsoft resource icons.

GitHub-centric build stories can opt into GitHub branding: Primer semantic light/dark
themes, Octicons, GitHub Docs evidence and correct repository/workflow/runner boundaries.
Ask for "GitHub branding" or a "GitHub-centric build story"; Azure remains the default.
See [GitHub profile](references/GITHUB_BRAND.md) for the full contract.

## See both profiles

| Example | What it shows |
|---------|---------------|
| [Azure Daylight sample](https://github.com/VeVarunSharma/azure-html-storytelling/blob/main/examples/sample-deck.html) | 13 slide patterns, an animated workflow and a private Azure architecture on slide 8. |
| [GitHub build story](https://github.com/VeVarunSharma/azure-html-storytelling/blob/main/examples/github-build-story.html) | Four slides covering the build flow, repository/runner architecture on slide 2, environment rules and sources. |

See the [rendered story and architecture gallery](https://github.com/VeVarunSharma/azure-html-storytelling#what-a-deck-looks-like)
for both profiles, including light/dark examples. GitHub displays HTML as source:
select **Download raw file**, then open the saved file in a browser. Neither example
needs a server or a second plugin. The GitHub example already selects its profile.

## Install

Copy this whole folder (keep the name `html-storytelling`) to one of:

| Tool | Location |
|------|----------|
| GitHub Copilot CLI / app (personal) | `~/.copilot/skills/html-storytelling/` (Windows: `%USERPROFILE%\.copilot\skills\html-storytelling\`) |
| A repository (shared with the team) | `.github/skills/html-storytelling/` |
| Claude Code (personal) | `~/.claude/skills/html-storytelling/` |

Then, once per machine (from this folder):

```text
python --version                              # 3.9 or later
pip install -r scripts/requirements.txt       # Playwright (render checks) and Pillow (contact sheets)
```

Microsoft Edge is used for render checks. Without Edge: `python -m playwright install chromium`
and pass `--browser chromium` to `render_check.py`.

## Use

Just ask; the skill triggers on requests such as:

- "Create an HTML presentation, PowerPoint style, explaining <topic> to <audience>, with
  resource-level architecture diagrams and official icons. Reference official docs."
- "Create a GitHub-themed HTML build story with repository, workflow and runner
  boundaries, using official GitHub sources."
- "Turn these notes into a one-page visual explainer."
- "Animate this workflow step by step."
- "Keep slides 1, 4 and 9 in a new HTML and add a slide answering <question>."

No style prompt is needed — the style contract is built in.

## What is inside

| Path | Purpose |
|------|---------|
| `SKILL.md` | Instructions the agent follows |
| `assets/deck-template.html` | Design system + engine + 13 sample slides (open it in a browser to see every pattern; icons appear after the sprite is built) |
| `assets/icon-map.default.json` | Stable icon ids mapped to official icon files |
| `assets/github-slides.html` | GitHub build-story content starter for the shared template |
| `assets/github-DESIGN.md` | Primer-led reusable design contract, informed by the Constellation example |
| `assets/primer-primitives.json` | Pinned functional-token snapshot with provenance; the template already embeds it and its license |
| `scripts/build_icon_sprite.py` | Downloads official icon packs (cached), sanitises SVGs, injects them into a deck |
| `scripts/check_deck.py` | Static quality gate (offline, icons, sources, emoji, privacy, links) |
| `scripts/render_check.py` | Browser quality gate (overlaps, spills, line crossings, navigation, print) |
| `references/` | Design system, slide patterns, architecture grammar, icons, evidence, modes, QA |

## Try the template

1. Copy `assets/deck-template.html` to a scratch folder as `demo.html`.
2. From this folder run:
   `python scripts/build_icon_sprite.py build --map assets/icon-map.default.json --inject <scratch>/demo.html --prune`
3. Open `demo.html` in a browser (double-click works; no server needed).

For a GitHub story, set `data-brand="github"` on the root HTML element and replace
the sample slides with `assets/github-slides.html`, then adapt them to the actual
request before building icons. The default template uses `data-brand="azure"`.
The root attribute travels with the saved file.

`?brand=github` or `?brand=azure` overrides styling for that view without rewriting
content or the file. Light/dark is independent: use the theme toggle, `?theme=light`
or `?theme=dark`; combine settings with `?brand=github&theme=dark`. To open the
downloaded GitHub example at its architecture in dark mode, use
`github-build-story.html?theme=dark#github-architecture`.
Primer system-font roles keep the file offline. Octicons are UI glyphs, not trademark
permissions.

For GitHub content, read `assets/github-DESIGN.md`: Primer is the design authority,
not an optional visual reference. React-based pages use supported Primer React
components with ThemeProvider/BaseStyles; this skill's offline HTML exports use a
small native navigation adapter instead, without React or CDN dependencies. Project
CSS only composes the README-driven shell and content patterns Primer does not supply.

Icons come from the official pages (Azure architecture icons, Microsoft Entra, Power
Platform, Microsoft Fabric) and the MIT-licensed Fluent UI System Icons and GitHub
Octicons. Product icons may be used in architecture diagrams, training material and
documentation; see `references/OFFICIAL_ICONS.md` for the terms.
