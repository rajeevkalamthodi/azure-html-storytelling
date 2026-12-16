# Resource-Level Architecture Diagrams

How to draw architecture slides that answer "what runs where, how does traffic flow,
and who can reach what" — with **official icons** inside one inline SVG. Start from
the worked example for the requested profile rather than an empty canvas.

| Profile | Worked example | Architecture view |
|---------|----------------|-------------------|
| Azure Daylight (default) | [Azure sample](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/sample-deck.html) | Slide 8, `#reference-architecture`: hub/spoke VNets, private endpoints and resource-level service placement. |
| GitHub / Primer (opt-in) | [Delivery](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-build-story.html) | Slide 3, `#github-architecture`: configuration, artifacts, runner execution and external runtime. |
| GitHub / Primer (opt-in) | [Runner hosting](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-runners-story.html) | Slides 3 and 4, `#hosted-runner-architecture` / `#self-hosted-runner-architecture`: hosting, access and operating responsibilities. |
| GitHub / Primer (opt-in) | [Enterprise governance](https://github.com/rajeevkalamthodi/azure-html-storytelling/blob/main/examples/github-governance-story.html) | Slide 2, `#governance-architecture`: enterprise/organization ownership, team access and configured policy. |

The [README gallery](https://github.com/rajeevkalamthodi/azure-html-storytelling#what-a-deck-looks-like)
shows rendered architecture screenshots for both. Download the raw HTML, open it in
a browser and append the listed fragment to jump to the diagram. GitHub examples
select `data-brand="github"`; `?brand=github` only previews styling and does not convert
an Azure diagram's content. Light/dark mode remains independent.

For GitHub-centric builds, use the same SVG primitives but follow the organization,
repository, workflow, runner, environment and external-host boundaries in
[GitHub profile](GITHUB_BRAND.md#3-github-architecture-grammar). Azure subnet/resource
rules below apply only to actual Azure-hosted components, not GitHub SaaS configuration.
For recommendations, use [GitHub Well-Architected](GITHUB_WELL_ARCHITECTED.md):
review Productivity, Collaboration, Application Security, Governance and Architecture,
then explain the relevant trade-offs and configured controls in the diagram.

## Contents
1. [Fidelity levels](#1-fidelity-levels)
2. [Canvas and grid](#2-canvas-and-grid)
3. [Containers](#3-containers)
4. [Resource tiles](#4-resource-tiles)
5. [Labels](#5-labels)
6. [Connectors, pins and legend](#6-connectors-pins-and-legend)
7. [Layout recipes](#7-layout-recipes)
8. [Truth rules](#8-truth-rules)
9. [Pre-flight checklist](#9-pre-flight-checklist)

## 1. Fidelity levels

| Level | Shows | Use when |
|-------|-------|----------|
| Context | Actors, the solution as one box, external systems | Opening "big picture" |
| Service | Azure services and main flows, no networks | Explaining capabilities |
| **Resource** (default when asked for architecture) | Tenant/subscription/resource group boundaries, hub and spoke VNets, subnets with names, private endpoints, NSG/UDR, DNS, gateways, identities, monitoring, numbered flows | Security, networking, landing-zone and design reviews |

A resource-level slide is not a pile of logos: every icon sits in the boundary where it
is deployed, and every arrow is a real, labelled flow.

## 2. Canvas and grid

```html
<div class="dia-wrap rv" style="--i:2">
  <svg class="dia" viewBox="0 0 1312 548" role="img" aria-label="One or two sentences describing the flow.">
    <defs><marker id="xx-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 0 10 5 0 10z" class="arrowhead strong"/></marker></defs>
    …
  </svg>
</div>
<div class="legend rv" style="--i:3;--cols:6">…</div>
```

- Full-width canvas: `viewBox="0 0 1312 548"` with a compact `h2` and a legend row. A
  split-column diagram: about `800 × 520`. Draw in viewBox units = stage pixels.
- Snap coordinates to a 2px grid; keep 12–16px inner padding in every container and
  24px **gutters** between columns — gutters are where connectors and pins live.
- Marker and gradient ids must be unique per slide: prefix with a slide code (`ra-arr`, `gw-arr`).
- Group each zone in `<g class="g-rv" style="--i:n">` so the diagram builds zone by zone.

**Sizing without empty bands.** An SVG keeps its aspect ratio and is centred inside its
box. `.dia-wrap` takes all the remaining slide height, so a diagram that is wider than
that space shows empty bands above and below it. Crop the viewBox to the drawing (no
empty margins), then choose:

| Diagram shape | Markup | Result |
|---------------|--------|--------|
| Fills most of the slide (full-width architecture) | `<div class="dia-wrap"><svg class="dia" …>` | Scales to the free height |
| Wide strip, or a diagram with other content above/below it | `<div class="fill"><svg class="dia w" …>…other blocks…</div>` | Full width, natural height, centred as a group |
| Diagram in a split column | `<div class="stack"><svg class="dia w" …></div>` | Column width, natural height |

If `render_check.py` reports a `bands` warning on a diagram slide, the viewBox is too
wide for the space: crop it, switch to `svg.dia.w` inside `.fill`, or give it more height.

## 3. Containers

| Boundary | Markup | Label |
|----------|--------|-------|
| Tenant / Entra | `rect.box.zone` (dashed) | `text.t2` "MICROSOFT ENTRA TENANT" |
| Management group / subscription | `rect.box.zone2` (tinted) + `#az-mg` / `#az-sub` icon 22px | `t2` "SUBSCRIPTION · CONNECTIVITY" |
| Resource group | `rect.box.sub` (fine dashes) + `#az-rg` | `lbl` "rg-ai-prod" |
| Hub VNet | `rect.box.zone2` + `#az-vnet` 22px | `t2` "HUB VNET" (address space optional) |
| Spoke VNet | `rect.box.zone` + `#az-vnet` 22px | `t2` "SPOKE VNET · AI WORKLOAD" |
| Subnet | `rect.box.sub` (or `.box.az` to highlight) | `lbl` "snet-pe · private endpoints" |
| PaaS outside VNets | `rect.box.zone2` column | `t2` "PAAS · PRIVATE LINK ONLY" |
| On-premises / other cloud | `rect.box.grey` | `t2` "ON-PREMISES" |
| Internet / users | `rect.box` tile with `#az-users` | title + sublabel |
| Risk / exception area | `rect.box.warnz` | `lbl` describing the exception |

Nest strictly: a tile inside a subnet inside a VNet inside a subscription. Radii:
zones 16, subnets 12, tiles 10.

## 4. Resource tiles

| Tile | Geometry (viewBox units) | Icon | Text |
|------|--------------------------|------|------|
| Row tile | `w 188–212 × h 52`, `rx 10` | 30px at (x+10, y+11) | title 12.5px/600 at (x+48, y+22); sublabel `.lbl` at (x+48, y+40) |
| Tall tile | `w 188–212 × h 84–100` | 28–32px | title + sublabel, third `.lbl` line at y+70 |
| Square tile (PE row) | `78 × 78`, `rx 10`, step 86px | 36px at (21, 10) | centred `.c` label at y 64, 11.5px |
| Subnet header | — | 22px | 12.5px/600 header text |
| Inline mini icons | — | 20px | NSG, UDR, policy badges beside a note |

Emphasise the hero resource with `.box.hl`; keep everything else `.box`. Use the same
icon for the same service everywhere in the deck.

Icon choice follows the **deployed resource**: an API Management instance used as an AI
gateway is `az-apim` labelled "API Management (AI gateway)"; reserve `az-aigw` for the
AI Gateway experience the docs name as such, and never use both for the same box. Private
DNS zones use `az-dns` labelled "Private DNS zone" (the pack has no separate icon); the
hub's resolver is `az-dnsr`.

## 5. Labels

- Use the **current official product name** on first mention (check the docs):
  Microsoft Foundry, Azure AI Search, Azure API Management, Microsoft Entra ID,
  Azure Cosmos DB, Azure Monitor, Application Insights, Azure Firewall, Azure Bastion.
  Short forms (AI Search, App Gateway) are fine inside tiles once established.
- Sublabel = the resource's **role here** ("AI gateway (internal)", "egress allow-list"),
  not a marketing description.
- Fit check before drawing: width ≈ characters × 0.58 × font-size (semibold 0.62).
  A 190-wide tile with a 48px text indent fits ~18 semibold characters at 12.5px or
  ~22 regular characters at 11.5px. Shorten or use a tall tile rather than shrinking text.
- Container headers in `t2` caps; subnet names lower-case as deployed (`snet-agents`).
- Resource names, SKUs, CIDRs and policy names in monospace: add `mono` to the text
  (`<text class="lbl mono">llm-token-limit</text>`); no inline `font-family` needed.
- Notes that apply to a whole zone go on one `.lbl` line at the bottom of that zone.

## 6. Connectors, pins and legend

| Meaning | Class | Marker |
|---------|-------|--------|
| Request / data flow (animated) | `path.flow` | `arrowhead strong` |
| Management, control, deployment | `path.ln` | `arrowhead` |
| Association, peering, replication | `path.ln.thin` + `stroke-dasharray="4 4"` | none |
| Internet egress / risk path | `path.flow.warn` | `arrowhead warn` |
| AI-specific traffic (optional) | `path.flow.ai` | `arrowhead strong` |

- Orthogonal routes only: `M x y H x V y`. Run them through gutters, never through text,
  icons or tiles. End a path ~3px before the target edge so the arrowhead touches it.
- Label a line with a pill: `<g class="pill"><rect … rx="11"/><text …>approved FQDNs</text></g>`
  (`.pill.warn` for egress). Pills are excluded from the line-crossing check.
- **Pins**: `circle.pin r=11` + `text.pin-t` on the connector, numbered in reading order,
  at most 7. Explain each in the `.legend` row below (`--cols` = number of pins).
- Add a legend of line types only when two or more types appear.

## 7. Layout recipes

**Hub-and-spoke landing zone (template).** Columns left→right: users (0–132) ·
hub VNet (156–372: firewall, Bastion, DNS resolver, ER/VPN gateway, Policy) · gutter ·
spoke VNet (396–1048: ingress row of three subnets; delegated compute subnet; private
endpoint subnet) · gutter · PaaS column (1072–1312). Corporate users enter the hub
gateway from the bottom-left; egress returns to the hub firewall in amber.

**Private endpoint pattern.** Consumer subnet → private endpoint NIC (`#az-pe`) in
`snet-pe` → PaaS service (outside the VNet) with "public access disabled"; private DNS
zone (`#az-dns`) linked to the VNet and resolved through the hub DNS resolver (`#az-dnsr`).

**AI gateway.** Apps (left) → API Management (`#az-apim`, or `#az-aigw` where the docs use
the AI Gateway name) in the middle → model deployments / agent endpoints on the right
(several regions or projects stacked). Annotate gateway policies as pills on the
inbound line (token limits, semantic cache, content safety, logging) only if those
policies are part of the design.

**Identity flow.** Users and workloads (left) → Microsoft Entra ID (`#entra-id`) issuing
tokens → resources on the right with RBAC role pills; managed identities (`#az-mi`)
attached to compute tiles.

**Multi-subscription / environment view.** Management group tree on the left
(`#az-mg` → `#az-sub`) and repeated identical spokes for dev/test/prod on the right,
each spoke drawn compactly (header + 3–4 tiles).

## 8. Truth rules

- Draw only what the solution has, or label the slide **Proposed** in the eyebrow.
- Do not imply a feature configures itself (automatic failover, automatic DLP, automatic
  merges) unless the official docs say so; show the policy/config that achieves it.
- Distinguish GA and Preview in labels or tags when a resource's capability is in preview.
- Keep GitHub as GitHub and Azure DevOps as Azure DevOps; never substitute one product's
  icon for another to make a drawing look more "Azure".
- When docs show a reference architecture, cite it in the footer and say what you
  adapted.

## 9. Pre-flight checklist

1. Every icon is official and present in the sprite (`check_deck.py` reports missing ids).
2. Every resource sits in the boundary where it is deployed.
3. Every arrow has a direction, a meaning and (if important) a pin explained in the legend.
4. No label spills out of its tile, no line crosses a label or icon, no icon covers text
   — `render_check.py` reports `spills`, `crossings` and `iconText` as errors.
5. Text ≥ 11.5px at stage size; the diagram is legible at 1366×768.
6. `aria-label` describes the main flow in plain words.
7. Phones shrink a 1312-wide diagram to an overview (users can pinch-zoom), so the slide
   must also explain it in text: a `.legend`, list or table below the diagram.
   `render_check.py` warns (`phoneWarn`) when a diagram is unreadable on a phone and
   nothing on the slide explains it.
