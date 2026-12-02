# GitHub architecture stories

**GitHub story path (opt-in)** | [Azure story path and original screenshots](azure-examples.md) | [Both paths](../README.md#choose-your-story-path)

Three generic, seven-slide examples show the opt-in GitHub profile: expressive
original covers, official Octicons, Primer semantic tokens and architecture decisions
grounded in GitHub Well-Architected. These are rendered HTML stories, not GitHub product
screenshots or customer presentations. [Azure Daylight remains the default](../README.md#azure-daylight).

## Open an example

| Story | Downloadable HTML | Main architecture anchor |
|-------|-------------------|--------------------------|
| Software delivery | [github-build-story.html](../examples/github-build-story.html) | `#github-architecture` |
| Runner hosting | [github-runners-story.html](../examples/github-runners-story.html) | `#self-hosted-runner-architecture` |
| Enterprise governance | [github-governance-story.html](../examples/github-governance-story.html) | `#governance-architecture` |

GitHub displays HTML as source. Select **Download raw file**, save it, then open the
file in your browser. No server is required. Append the anchor to the local file URL
to open a specific slide; put query settings before the anchor.

```text
github-build-story.html?theme=dark#github-architecture
github-runners-story.html?theme=light#hosted-runner-architecture
github-runners-story.html?theme=dark#self-hosted-runner-architecture
github-governance-story.html?theme=dark#governance-architecture
```

All three files have `data-brand="github"` authored on the root HTML element.
`?brand=github` or `?brand=azure` only overrides appearance for that view; it does not
rewrite content or the file. The theme toggle, `?theme=light` and `?theme=dark` work
independently. Combine overrides with `?brand=github&theme=dark`.

## Software delivery

The [delivery story](../examples/github-build-story.html) follows a repository event
through a workflow, job and runner; shows review and dependency controls; and separates
environment rules from cloud trust. Its original cover uses commit and pull-request
geometry, not a real contribution graph.

![Light GitHub delivery cover with commit, pull-request and deployment Octicons in an original square-based composition](images/preview-github-story.png)

**Architecture, slide 3:** configuration and artifacts are separate from runner
execution and the external application host. The diagram distinguishes scheduling
from build-output movement; deployment access must be configured.

![Delivery architecture showing repository configuration, workflow artifacts, hosted jobs and a separate customer application host](images/preview-github-architecture.png)

**Dark cover:** identical content, independent light/dark state.

![Dark GitHub delivery cover with licensed Octicons and a green divider separating text from original illustration](images/preview-github-dark.png)

Design reasoning: [Effective CI](https://learn.github.com/well-architected/productivity/recommendations/effective-ci),
[Actions reusability](https://learn.github.com/well-architected/collaboration/recommendations/scaling-actions-reusability)
and [workflow security](https://learn.github.com/well-architected/application-security/recommendations/actions-security).
The relevant pillars are Productivity, Collaboration, Application Security and Architecture.

## Runner hosting

The [runner story](../examples/github-runners-story.html) compares GitHub-hosted and
self-hosted execution. Slide 3 shows hosted execution; slide 4 shows an illustrative
customer-managed Actions Runner Controller (ARC) option.

![Light self-hosted runner architecture with GitHub Actions outside a customer-managed Kubernetes cluster containing ARC and ephemeral runners](images/preview-github-runners.png)

![The same ARC architecture in dark mode, retaining separate control-plane and customer-infrastructure boundaries](images/preview-github-runners-dark.png)

The listener initiates HTTPS communication with GitHub; ARC requests scaling through
Kubernetes. Cluster ownership includes images, capacity, egress, isolation and logs.
Ephemeral pods and runner groups do not create a complete security boundary.
Private access from a hosted runner needs an explicitly configured solution.

Design reasoning: [Deploying ARC](https://learn.github.com/well-architected/architecture/recommendations/deploying-actions-runner-controller)
and [private-access choices](https://learn.github.com/well-architected/architecture/recommendations/hosted-runner-private-networking).
The relevant pillars are Architecture, Application Security and Productivity.

## Enterprise governance

The [governance story](../examples/github-governance-story.html) separates ownership,
access, policy and audit evidence. Its architecture is slide 2.

![Light governance architecture showing an external identity provider, Enterprise Cloud administration and an organization containing teams, repositories and configured rules](images/preview-github-governance.png)

![Dark governance architecture with the same enterprise, organization, team and repository relationships](images/preview-github-governance-dark.png)

Teams receive repository access; repositories are owned by organizations. These are
administrative relationships, not runtime networks. The story compares personal-account
and Enterprise Managed Users models without merging their provisioning assumptions.
Rulesets need configured targets and bypass handling; audit collection needs a review
and response process.

Design reasoning: [Governance and administration essentials](https://learn.github.com/well-architected/governance/recommendations/governance-administration-essentials).
The relevant pillars are Governance, Collaboration and Application Security.

## Icons and brand expression

The [Brand Toolkit](https://brand.github.com/graphic-elements/iconography) names
Octicons as its default icon family. The skill adds 19 reusable concept mappings for
ownership, identity, branches, review, scanning, dependencies, hosting and operations.
See the [full vocabulary](../skills/html-storytelling/references/OFFICIAL_ICONS.md#3-id-vocabulary).

Icons have visible names where they convey meaning. An Octicon is not a product logo,
a plan entitlement or proof that a feature is enabled. Its MIT notice is embedded
with the SVG sprite. The original cover geometry is decorative, not activity data.
Spot artwork, mascots and product logo lockups are not bundled.

Primer governs functional colors, controls, typography and accessibility. The
[GitHub design contract](../skills/html-storytelling/assets/github-DESIGN.md) describes
the cover/section recipes and how the Toolkit informs composition without replacing
semantic UI roles.

## How the framework informs recommendations

GitHub's five pillars are **Productivity, Collaboration, Application Security,
Governance and Architecture**. Review all five, then select the relevant principles,
checklists and recommendations for the scenario.

The examples attach recommendations to specific controls and trade-offs. GitHub Learn
supplies design reasoning; GitHub Docs verifies behavior, configuration and availability.
They are not certified architectures, completed assessments or compliance guarantees.
The [authoring guide](../skills/html-storytelling/references/GITHUB_WELL_ARCHITECTED.md)
provides the reusable workflow.

## Refresh the runner and governance images

Build the examples with `python tools\build_example.py`. Use the existing renderer
from the repository root; the screenshots here are unedited 1600-by-900 captures.

```powershell
python skills\html-storytelling\scripts\render_check.py examples\github-runners-story.html --sizes 1600x900 --slides self-hosted-runner-architecture --theme both
python skills\html-storytelling\scripts\render_check.py examples\github-governance-story.html --sizes 1600x900 --slides governance-architecture --theme both
Copy-Item examples\github-runners-story-qa\light-1600x900\04-self-hosted-runner-architecture.png docs\images\preview-github-runners.png
Copy-Item examples\github-runners-story-qa\dark-1600x900\04-self-hosted-runner-architecture.png docs\images\preview-github-runners-dark.png
Copy-Item examples\github-governance-story-qa\light-1600x900\02-governance-architecture.png docs\images\preview-github-governance.png
Copy-Item examples\github-governance-story-qa\dark-1600x900\02-governance-architecture.png docs\images\preview-github-governance-dark.png
```

The [README](../README.md#refresh-documentation-screenshots) has the delivery capture
commands. Review the images before replacing them. Keep QA outputs Git-ignored and
use only generic examples, never customer presentations.
