---
version: "1"
name: "GitHub storytelling with Primer"
description: "Content-first GitHub stories, architecture diagrams and resource pages."
colors:
  canvas: "#FFFFFF"
  canvas-muted: "#F6F8FA"
  foreground: "#1F2328"
  foreground-muted: "#59636E"
  accent: "#0969DA"
  accent-muted: "#DDF4FF"
  on-emphasis: "#FFFFFF"
  border: "#D1D9E0"
  success: "#1A7F37"
  attention: "#9A6700"
  danger: "#D1242F"
  done: "#8250DF"
typography:
  page-title:
    fontFamily: "system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: 2rem
    fontWeight: 600
    lineHeight: 1.5
  body:
    fontFamily: "system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.5
  control:
    fontFamily: "system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.5
rounded:
  control: 6px
  feature: 12px
spacing:
  compact: 8px
  content: 16px
  section: 24px
components:
  content-surface:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
  information:
    backgroundColor: "{colors.accent-muted}"
    textColor: "{colors.foreground}"
    rounded: "{rounded.control}"
---

# Design authority

Read this contract before composing GitHub-themed UI or stories.
**Primer is the design authority:** use
[Primer React](https://primer.style/product/getting-started/react/) for supported
interactive React components, [Primer Primitives](https://github.com/primer/primitives)
for semantic tokens, and [Octicons](https://primer.style/octicons/) for interface icons.
The [Brand Toolkit](https://brand.github.com/) governs brand expression and permitted
logo usage, not functional UI colors or component behavior.

The YAML contains light-mode references for DESIGN.md-aware tools. **Runtime CSS uses
Primer functional variables, not these literal values.** This is an original reusable
contract informed by the [Constellation example](https://github.com/microsoft/github-constellation-software/blob/main/DESIGN.md).
It does not inherit that project's identity, logos or exact page layout.

## Colors and state

Use `--bgColor-default`, `--bgColor-muted`, `--fgColor-default`, `--fgColor-muted`,
`--fgColor-accent`, `--borderColor-default` and `--focus-outlineColor`. Pair emphasis
backgrounds with their documented foreground roles. Do not consume base color scales
directly or introduce a parallel palette.

Neutrals carry the content. Accent identifies links, focus, selection and meaningful
flows, not decoration. Success, attention, danger and done identify actual states;
pair them with words or a labelled Octicon. All patterns support light and dark.
A restrained brand-green rule is allowed in presentation framing, never as a blanket
replacement for semantic states. No fixed-color logo exception is assumed.

## Typography and reading

Use Primer functional font, weight, size and line-height roles. The system stack works
offline without downloading fonts. Monospace is for code and identifiers, not a
technical costume. Align prose left, keep reading lines around 80 characters or less,
and use weight and space before color for hierarchy.

Keep semantic heading order. Page titles and body text follow Primer typography;
16:9 presentation headlines and diagram labels retain the deck's documented stage-size
scale for projection. Do not force page-sized typography into a slide or shrink
required content below the diagram text floor.

## Layout, depth and shape

Compose the README-driven page shell and content patterns Primer does not provide.
Use semantic spacing, border and radius roles. Favor flat, border-first grouping over
routine shadows, decorative gradients, glass effects or a card around every paragraph.
Reserve raised surfaces for meaningful overlays/media, not every content section.

Resource pages have a readable main column, optional navigation and optional local TOC;
remove secondary regions before squeezing the article. Preserve every action on narrow
screens. Decks keep the shared 16:9 stage, responsive reading mode, section menu and
print pagination. Do not copy documentation-site breakpoints into slide geometry.

## Components and CSS boundary

For React pages, use `@primer/react` with `ThemeProvider`, `BaseStyles` and the official
light/dark CSS imports from `@primer/primitives`. Use `@primer/octicons-react` for
interface icons. Prefer documented components, props and variants over new controls
or overrides of Primer internals. Project CSS only composes the page shell and
content patterns Primer does not supply; do not introduce a second UI library.

For this skill's standalone HTML exports, the approved exception is a small native
HTML navigation adapter around the existing deck engine. Inline the pinned Primer
functional token snapshot and licensed Octicons; do not add React, imports, fonts or
CDNs at runtime. These are **not Primer React components**. The offline exception is
not permission to build a competing component library.

Buttons retain rest, hover, active, focus-visible and disabled states. Navigation
identifies the current item with `aria-current` and a non-color cue. Preserve keyboard
operation, descriptive accessible names and menu dismissal. Tables remain semantic;
overflowing tables use one intentional horizontal scroll region. Images preserve
aspect ratio. External resource links use an external-link Octicon where space allows.

## Presentation expression

The [Brand Toolkit](https://brand.github.com/graphic-elements/iconography) makes
Octicons the default, with separate large-format spot artwork. Expand the semantic
Octicon vocabulary before adding decoration. Do not extract icons from toolkit
screenshots or bundle spot artwork, mascots or lockups without verified permission.

Use `.slide.title.gh-cover` with the existing `.title-grid`, `.title-copy` and
`.title-art` for expressive covers. An original `.gh-art` SVG combines square-based
geometry, `.route` paths, `.node` commit circles and official Octicons in `.tile`
surfaces. `.square.accent` and `.tile.accent` use Primer roles. These are original
illustrations, not measured contribution data or imitations of a product screen.

Keep the metaphor specific: a branch/review path for delivery, separate execution
lanes for runners, and a policy/ownership lattice for governance. Put explanatory
copy outside decorative SVGs; use `aria-hidden="true"` on decorative art.

Use `.gh-section` for the text side of a section or longer-deck chapter composition;
pair it with a relevant icon grouping instead of a generic orbit. Short decks still
skip standalone chapter openers. `.gh-pillars` holds plain-language framework labels,
not achievement badges or scores.

Follow the Toolkit's [layouts](https://brand.github.com/graphic-elements/layouts)
and [technical diagram guidance](https://brand.github.com/graphic-elements/diagrams):
neutral text surfaces, a disciplined grid and restrained green framing. Keep square
patterns and expressive art on covers/sections, not behind technical labels or
connectors. Do not use decorative gradients or color as the only meaning.

## Architecture and evidence

Custom SVG is for original presentation geometry and architecture connectors, not
hand-drawn interface icons or product logos. Draw the actual organization, repository, workflow, runner,
environment and runtime boundaries. Label proposed configurations. Cite live GitHub
Docs for capabilities and keep plan, visibility and permission caveats with the claim.
Use [GitHub Well-Architected](../references/GITHUB_WELL_ARCHITECTED.md) for architectural
reasoning: name the relevant pillar, recommendation and trade-off. This does not
change Primer's visual authority or establish certification.

## Quality and reuse

Check light/dark, narrow/regular/wide layouts, visible focus, contrast, keyboard
navigation, reduced motion and offline operation. Never use color alone as evidence
of success. Preserve source footers and source dates.

Load this file as guidance for each GitHub story; do not emit an extra DESIGN.md for
every deck. When a project asks for its own design contract, adapt this example to
that project's README and actual surfaces, keeping the authority and CSS boundary.
