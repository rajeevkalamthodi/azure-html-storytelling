# Official Icons

Decks use **only official Microsoft/GitHub SVG artwork**, inlined once as a `<symbol>`
sprite and referenced with `<svg><use href="#id"/></svg>`. Never redraw a product logo,
never use emoji, dingbats, clip art or raster screenshots of icons.

## Contents
1. [Sources and terms](#1-sources-and-terms)
2. [Building the sprite](#2-building-the-sprite)
3. [ID vocabulary](#3-id-vocabulary)
4. [Name gotchas](#4-name-gotchas)
5. [Using icons in slides](#5-using-icons-in-slides)
6. [When an icon is missing](#6-when-an-icon-is-missing)

## 1. Sources and terms

| Pack (`spec` prefix) | Official page | Contains |
|----------------------|---------------|----------|
| `azure` | https://learn.microsoft.com/azure/architecture/icons/ | ~700 Azure service icons incl. Microsoft Foundry, Foundry Agent Service, AI Gateway (V24, July 2026) |
| `entra` | https://learn.microsoft.com/entra/architecture/architecture-icons | Microsoft Entra ID, ID Governance, Workload ID, Private/Internet Access, Verified ID |
| `powerplatform` | https://learn.microsoft.com/power-platform/guidance/icons | Copilot Studio, Agent 365, Power Apps/Automate/Pages, Dataverse, AI Builder |
| `fabric` | https://learn.microsoft.com/fabric/fundamentals/icons | Fabric, OneLake items, Purview and ~380 Fabric item icons (sizes 16–64) |
| `fluent` | https://github.com/microsoft/fluentui-system-icons (MIT) | Generic concept glyphs: person, document, shield, key, clock, rocket… |
| `octicon` | https://github.com/primer/octicons (MIT) | GitHub mark (`mark-github`) and GitHub UI glyphs |

Other official sets (download manually and use `file:` specs): Dynamics 365 icons
(https://learn.microsoft.com/dynamics365/get-started/icons). The Microsoft 365 icon page
is archived; prefer current product icons from the packs above.

**Terms (product icon packs):** Microsoft permits use in architectural diagrams,
training materials and documentation. Do not crop, flip, rotate, distort or recolour
product icons; place the product name near the icon; never use Microsoft icons to
represent a non-Microsoft product. Entra icons must not be used in marketing
communications. Fluent and Octicons are MIT-licensed UI glyphs and may follow the theme
colour.

Octicons concept glyphs are not GitHub product logo lockups, and their MIT license
does not grant trademark rights. The builder embeds `assets/octicons-LICENSE.txt`
inside sprites containing Octicons, including when retained during reinjection.
For GitHub stories prefer `gh-repo`, `gh-pr`, `gh-workflow`, `gh-runner`, `gh-check`,
`gh-lock` and other `gh-*` concepts; see
[GitHub profile](GITHUB_BRAND.md#4-icons-logos-and-permitted-use) for logo/legal guidance.
The legacy `gh` mark must not be used as this project's identity.
The [Brand Toolkit iconography page](https://brand.github.com/graphic-elements/iconography)
also identifies Octicons as the default. Its larger spot illustrations are a separate
artwork category, not a replacement for diagram glyphs and not covered by the Octicons
MIT notice. Do not trace them or extract them from screenshots.

## 2. Building the sprite

All commands run from anywhere; `<skill>` is the folder containing `SKILL.md`.
Packs are discovered from the official pages, downloaded once and cached
(`%LOCALAPPDATA%/html-storytelling/icon-cache` or `~/.cache/html-storytelling/icon-cache`;
override with `HTML_STORYTELLING_CACHE`).

```text
python <skill>/scripts/build_icon_sprite.py search "front door" "key vault" "copilot studio"
python <skill>/scripts/build_icon_sprite.py build --map <skill>/assets/icon-map.default.json --inject deck.html --prune
python <skill>/scripts/build_icon_sprite.py build --icon az-purview="fabric:purview_24_color.svg" --inject deck.html
python <skill>/scripts/build_icon_sprite.py list --inject deck.html
python <skill>/scripts/build_icon_sprite.py gallery deck.html --out icon-gallery.html
```

- `build --map … --prune` builds only the ids the deck references and keeps existing
  symbols; add `--replace` to rebuild the sprite from scratch.
- Spec forms: `azure:Key Vaults` (name search, exact match wins),
  `azure:security/10245-icon-service-Key-Vaults.svg` (exact file),
  `fluent:shield_checkmark:24:regular`, `octicon:mark-github:24`, `file:C:/path/icon.svg`.
- When the build prints `~ chose X; alternatives …`, confirm the choice or pin the exact
  file path in your map.
- Offline? Pass a downloaded official zip: `--zip azure=C:/Downloads/Azure_Public_Service_Icons_V24.zip`.

What the builder does to each SVG: removes scripts, comments, `<title>`, `<style>`,
event handlers and external references; inlines class styles; prefixes **every id and
`url(#…)` reference** with the symbol id (official icons reuse gradient ids, which
otherwise corrupt each other on one page); converts `xlink:href` to `href`; records the
source file in `data-src`. Product artwork is never altered otherwise.

## 3. ID vocabulary

Use the stable ids in `assets/icon-map.default.json` so slides can be copied between
decks. Conventions: `az-*` Azure services, `entra-*` Entra, `pp-*` Power Platform,
`fab-*` Fabric, `gh-*` GitHub concepts, `gh` legacy GitHub mark, `f-*` Fluent concept
glyphs, `ph` neutral placeholder.

| GitHub concepts | Stable IDs |
|-----------------|------------|
| Ownership and access | `gh-org`, `gh-team`, `gh-person`, `gh-identity`, `gh-key` |
| Change and review | `gh-repo`, `gh-issue`, `gh-pr`, `gh-branch`, `gh-commit`, `gh-merge`, `gh-review` |
| Security and dependencies | `gh-shield`, `gh-lock`, `gh-policy`, `gh-codescan`, `gh-dependabot`, `gh-dependencies` |
| Build and hosting | `gh-workflow`, `gh-runner`, `gh-code`, `gh-check`, `gh-package`, `gh-cloud`, `gh-container`, `gh-deploy` |
| Operations and review | `gh-audit`, `gh-checklist`, `gh-metrics` |
| Developer tools | `gh-codespaces`, `gh-copilot` |

Concept glyphs do not imply product availability. For example, label `gh-cloud` with
the actual external hosting role, and `gh-policy` with the configured rule.

Frequently used: `az-foundry`, `az-project`, `az-agentsvc`, `az-models`, `az-iq`,
`az-openai`, `az-safety`, `az-search`, `az-apim`, `az-aigw`, `az-appgw`, `az-afd`,
`az-fw`, `az-vnet`, `az-subnet`, `az-pe`, `az-dns`, `az-dnsr`, `az-bastion`, `az-er`,
`az-nsg`, `az-udr`, `az-appsvc`, `az-func`, `az-aca`, `az-aks`, `az-acr`, `az-cosmos`,
`az-storage`, `az-sql`, `az-kv`, `az-mi`, `entra-id`, `az-appi`, `az-law`, `az-monitor`,
`az-policy`, `az-defender`, `az-sentinel`, `az-mg`, `az-sub`, `az-rg`, `az-cost`, `az-lz`,
`pp-copilot-studio`, `pp-agent365`, `fab-fabric`, `fab-purview`, `gh`.

Add new ids to your deck's map file (copy the default map next to the deck) rather than
editing the default map, unless the id is broadly reusable.

## 4. Name gotchas

Icon file names lag behind product renames. Search by the older name when needed:

| Product today | Icon file name in the pack |
|---------------|----------------------------|
| Azure AI Search | `Cognitive-Search` |
| Azure AI Document Intelligence | `Form-Recognizers` |
| Microsoft Foundry | `AI-Foundry` (also `Foundry-Project`, `Foundry-Agent-Service`, `Foundry-Models`, `Azure-AI-Foundry-IQ`) |
| Azure Front Door | `Front-Door-and-CDN-Profiles` |
| Azure API Management | `API-Management-Services` (AI Gateway has its own `AI-Gateway` icon) |
| Microsoft Entra ID | `entra:Microsoft Entra ID color icon` (Azure pack has Entra feature icons) |
| Microsoft Sentinel | `Azure-Sentinel` |
| Container Apps | `Container-Apps-Environments` |
| Microsoft Purview | Fabric pack `purview_24_color` |
| Private DNS zone | No separate icon: use `az-dns` (DNS Zones) labelled "Private DNS zone"; the resolver is `az-dnsr` |
| API Management as an AI gateway | `az-apim` for the deployed instance; `az-aigw` (AI Gateway icon) only for the AI Gateway experience the docs name as such. Never both for one box |

Always label the icon with the current product name in the slide, whatever the file is called.

## 5. Using icons in slides

```html
<svg class="ic" aria-hidden="true"><use href="#az-kv"/></svg>          <!-- HTML: size via CSS class -->
<use href="#az-kv" x="1096" y="296" width="30" height="30"/>            <!-- inside a diagram svg -->
```

- Sizes: 40px standalone, 34px in card headers, 30–36px in diagram tiles, 20–22px in chips,
  headers and badges. Never stretch: keep width = height.
- Decorative icons get `aria-hidden="true"`; meaning must also exist as text.
- Fluent glyphs inherit `color` (Azure by default via `.ichead`, `.ic`, `.chip`); product
  icons keep their own colours.
- Use one icon per concept consistently across the deck.

## 6. When an icon is missing

1. Search other packs and older names (section 4).
2. For a concept (not a product), prefer an official Octicon in GitHub stories or a
   Fluent glyph in Azure stories. Use an accurate text label, not a lookalike logo.
3. If no official icon exists, use `#ph` (dashed neutral square) **with a visible text
   label**, and tell the user which icon is missing. `check_deck.py` warns on `#ph`.
4. Never draw a lookalike of a trademarked logo or relabel another product's icon.
