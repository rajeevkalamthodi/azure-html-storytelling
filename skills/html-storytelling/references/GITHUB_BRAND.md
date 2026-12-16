# GitHub storytelling profile

An opt-in visual and content path for GitHub-centric builds. Azure Daylight remains
the default. This is an independent adaptation of public guidance, not an official
GitHub template or a claim of endorsement.

## 1. Select the profile

- Explicit "GitHub branding", "GitHub theme" or "GitHub-centric build story" requests
  select this profile. An explicit Azure theme or supplied reference takes precedence.
- Do not select it just because the agent is GitHub Copilot or the repository is hosted
  on GitHub. For mixed GitHub/Azure stories, follow the requested lead brand; preserve
  each product's actual identity and hosting boundaries.
- Start from `assets/deck-template.html` and set the root to
  `<html lang="en" data-brand="github" data-theme="light">`. The authored attribute
  travels with the offline file. `data-theme="dark"` alone is not a brand selection.
- `?brand=github` or `?brand=azure` previews a different visual profile without
  changing slides, sources, icons or the saved file. Invalid brand values retain the
  authored profile. Brand selection is not remembered across files.
- Light/dark is independent of brand: use the theme toggle, `?theme=light` or
  `?theme=dark`. Combine query settings with `?brand=github&theme=dark`; a slide
  fragment such as `#github-architecture` comes after the query.
- Page mode (`data-mode="page"`), workflow players, navigation, print and reduced
  motion use the same engine. There is no second CSS/JavaScript implementation.

Use `assets/github-slides.html` as a GitHub content starter: replace everything between
`SLIDES:START` and `SLIDES:END` with this fragment, then adapt the story, title, top-bar
text, diagram, sources and verification date to the request. Do not ship the Azure
samples with a green skin as a GitHub build story.

Example requests:

> Create a GitHub-themed HTML story explaining our pull request to deployment path,
> with runner boundaries and official GitHub sources.

> Create a one-page architecture diagram for a GitHub-centric build using GitHub
> branding. Show the repository, Actions jobs, runner hosting and deployment target.

### Worked example and screenshots

The [GitHub build story](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-build-story.html)
already selects this profile. Its seven slides show the build/review sequence,
repository versus runner architecture, deployment trust and design trade-offs. The
[README gallery](https://github.com/rajeevkalamthodi/azure-html-storytelling#what-a-deck-looks-like)
shows real GitHub story and architecture renders alongside the default Azure examples.

On GitHub, select **Download raw file** and open the saved HTML locally. Slide 3 is
the architecture view; append `#github-architecture` to the local URL to open it
directly, or `?theme=dark#github-architecture` for dark mode. This is an illustrative
design, not the repository's deployed infrastructure.

The [runner-hosting story](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-runners-story.html)
and [enterprise-governance story](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-governance-story.html)
each add seven slides. Their starters are `assets/github-runners-slides.html` and
`assets/github-governance-slides.html`. The
[full gallery](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/docs/github-examples.md)
includes architecture screenshots, deep links and framework guidance.

From a repository checkout, generate all four generic examples with
`python tools/build_example.py`. The README's
[screenshot refresh instructions](https://github.com/rajeevkalamthodi/azure-html-storytelling#refresh-documentation-screenshots)
use the existing renderer, not hand-drawn product UI or customer decks.

## 2. Visual contract

**Primer is the design authority.** Read the bundled
[GitHub DESIGN.md](../assets/github-DESIGN.md) before composing a GitHub story.
It is an original reusable contract informed by the user's
[Constellation example](https://github.com/microsoft/github-constellation-software/blob/main/DESIGN.md),
not a copy of that site's identity or page layout.

Use [Primer React](https://primer.style/product/getting-started/react/) for supported
interactive React components, [Primer Primitives](https://github.com/primer/primitives)
for semantic design tokens, and [Octicons](https://primer.style/octicons/) for interface
iconography. Project CSS only composes the README-driven page shell and content
patterns Primer does not provide. Do not override component internals when a documented
prop or variant exists, or introduce a second component library.

The [Brand Toolkit](https://brand.github.com/) guides brand expression and legal use.
It does not override Primer UI semantics. Consult current official guidance before
new work; a visual-guidance date is not verification of product capabilities.

| Role | GitHub profile |
|------|----------------|
| Surfaces and text | `--bgColor-default`, `--bgColor-muted`, `--fgColor-default`, `--fgColor-muted` |
| Links, focus, selection | `--fgColor-accent`, `--focus-outlineColor`, muted accent surface; selection also has a non-color cue |
| Buttons | Primer `--button-default-*` / `--button-primary-*` roles for rest, hover, active and disabled states |
| Type | Primer functional system/monospace stacks, weights and line heights; no required web fonts |
| Type scale | Primer control/body styles for UI; the shared stage-size scale for projection and diagram labels |
| Shape | Primer border/radius roles, flat content surfaces; 12px prominent slide frame |
| Motifs | Flat green rule, source footer, numbered flows and chapter progress; no Azure spectrum wash or blueprint corner |
| State | Functional success/attention/danger/done roles paired with text, never color alone |

The template's `--az`, `--azure-*` and `--cp-*` names remain compatibility aliases to
Primer roles, not an independently authored palette. Never consume Primer base color
scales directly or hard-code light colors in project CSS. Product SVGs retain their
real colors. Brand green is confined to the non-interactive presentation rule.

**Offline export boundary:** this skill does not build React applications. Its
standalone decks retain native HTML navigation adapters and inline a pinned, licensed
Primer Primitives snapshot plus Octicons. These adapters are not Primer React
components. No runtime imports, CDNs, fetches or font downloads are allowed.

`assets/primer-primitives.json` records the selected functional roles, source version,
archive integrity and source-file hashes. `tools/sync_primer_tokens.py` embeds that
snapshot and the MIT notice into the template. The exported selectors use the existing
`data-theme` state directly, so no second light/dark state can get out of sync.
For React-based projects, use official theme imports with `ThemeProvider` / `BaseStyles`
instead. Mona Sans is not separately bundled or required.

## 3. GitHub architecture grammar

For architecture recommendations, use [GitHub Well-Architected](GITHUB_WELL_ARCHITECTED.md).
Review its five pillars and connect each recommendation to the relevant component,
trade-off and current product documentation. A branded diagram is not a framework
assessment or certification.

Reuse the containers, tiles, connectors and pins from
[Architecture diagrams](ARCHITECTURE_DIAGRAMS.md); adapt their meaning to GitHub.
Never invent VNets or private endpoints for a GitHub-only architecture.

| Boundary or node | Show when relevant |
|------------------|--------------------|
| GitHub enterprise / organization | Policy and ownership boundary; do not imply it is a network or runtime host |
| Repository | Source, issues, pull requests, workflow files, repository configuration |
| GitHub Actions workflow | Trigger, jobs, dependencies, permissions and result; workflow definition is not a runner |
| Runner execution | GitHub-hosted vs self-hosted, selected OS/labels; self-hosted runners belong inside the actual customer/cloud host |
| Environment | Repository deployment rules and scoped secrets/variables; not a deployed application or cloud boundary |
| Packages / artifacts | Distinguish package registry, workflow artifacts and deployed output; label actual data movement |
| External runtime | The real application host, network, registry and identity boundary; use Azure icons only for actual Azure resources |
| Copilot / Codespaces / security | Named capability and verified role, not implied approval, universal availability or automatic remediation |

Story order: change or issue → pull request and review → workflow trigger → checks on
the chosen runner → build output → deployment job/environment gate → actual runtime.
Include only the steps the supplied design has. Label proposed or illustrative
configurations explicitly; do not claim this repository implements the sample flow.

Distinguish GitHub Actions, GitHub Copilot and GitHub Agentic Workflows when relevant.
Never draw autonomous merging, approval, security scanning, token issuance or OIDC trust
as automatic. Show the configured controls and consult the specific official docs.
Plan, visibility, runner type, permissions and preview caveats belong on the slide
making the claim, not only in an appendix.

## 4. Icons, logos and permitted use

Use `assets/icon-map.default.json` and the existing builder with `--prune`.
GitHub-only slides reference `gh-*`, so they do not require Microsoft icon packs.

| ID | Octicon / meaning |
|----|-------------------|
| `gh-repo`, `gh-issue`, `gh-pr` | Repository, issue, pull request |
| `gh-workflow`, `gh-runner`, `gh-code`, `gh-check` | Workflow, server glyph for runner, code, check result |
| `gh-shield`, `gh-lock`, `gh-package` | Security concept, access control, package |
| `gh-codespaces`, `gh-copilot` | Product UI glyphs; use visible product names |
| `gh-org`, `gh-team`, `gh-person`, `gh-identity`, `gh-key` | Ownership, access and identity concepts |
| `gh-branch`, `gh-commit`, `gh-merge`, `gh-review` | Changes and review, not automatic approval |
| `gh-codescan`, `gh-dependabot`, `gh-policy`, `gh-dependencies` | Named security/dependency capabilities and configured controls |
| `gh-cloud`, `gh-container`, `gh-deploy` | Actual external hosting and deployment roles |
| `gh-audit`, `gh-checklist`, `gh-metrics` | Audit evidence, design review and operational measures |

These are [Octicons](https://github.com/primer/octicons), MIT-licensed UI glyphs,
**not official product logo lockups**. A server glyph is not a dedicated GitHub Actions
logo. The builder embeds `assets/octicons-LICENSE.txt` in each Octicons sprite,
including when keeping existing symbols, and records the official source URL.

The existing `gh` (`mark-github`) ID remains for compatibility. It is a trademark-bearing
mark, not a general theme ornament; do not use it as this project's logo or treat the
Octicons license as trademark permission. Default GitHub examples use `gh-repo` instead.

Read the current [logo and legal guidance](https://brand.github.com/foundations/logo)
and obtain any required permission before using GitHub logos or artwork. Do not redraw,
alter, combine, distort or decorate marks; do not create a wordmark by pairing arbitrary
text with a glyph. Mascots and toolkit illustrations are not bundled. Use text labels
and licensed concept glyphs when approved logo assets are unavailable. Keep an
independent project identity and do not imply affiliation or endorsement.

## 5. Evidence and quality

Use live [GitHub Docs](https://docs.github.com/) for product capabilities,
[GitHub Well-Architected](https://learn.github.com/well-architected/) for architectural
principles and scenario trade-offs,
[GitHub Changelog](https://github.blog/changelog/) for dated releases, and official
product repositories for implementation-specific claims. Brand Toolkit and Primer
guide appearance, not Actions/Copilot capabilities. Azure-hosted parts still use
Microsoft Learn evidence. Preserve the same source footer, references date, offline,
accessibility, navigation and QA rules as Azure decks.

Run `check_deck.py --links` and `render_check.py --theme both --pdf` on the finished
artifact. Check both brand profiles when editing shared components. At minimum verify
light/dark controls and labels, diagram hosting boundaries, no runtime network access,
phone layout, keyboard/menu navigation, page mode and one slide per PDF page.
