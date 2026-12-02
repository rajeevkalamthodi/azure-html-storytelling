# GitHub Well-Architected storytelling

Use the [GitHub Well-Architected Framework](https://learn.github.com/well-architected/)
to explain **why a GitHub architecture is appropriate**, not just which products it
contains. It is guidance for design decisions, not a certification or compliance score.
Azure's Well-Architected pillars are a different framework.

## 1. Review the five pillars

The framework moves from pillars to design principles, checklists and scenario-based
recommendations. Fetch the relevant pages live before recommending a design.

| Pillar | Questions to ask | Evidence to show |
|--------|------------------|------------------|
| [Productivity](https://learn.github.com/well-architected/productivity/overview) | How quickly does a change get useful feedback? What is worth automating? | Job dependencies, reusable workflows, ownership of slow or flaky checks; measured outcomes only when supplied. |
| [Collaboration](https://learn.github.com/well-architected/collaboration/overview) | Who owns, reviews and maintains the work? How is knowledge shared? | Team access, review responsibilities and discoverable shared workflows. |
| [Application Security](https://learn.github.com/well-architected/application-security/overview) | Where does untrusted code run? Which identities, secrets and dependencies can it reach? | Explicit job permissions, configured scanning, deployment trust and isolation boundaries. |
| [Governance](https://learn.github.com/well-architected/governance/overview) | Which policies apply, who can bypass them, and who reviews the evidence? | Enterprise/organization/repository scope, configured rulesets, exceptions and audit ownership. |
| [Architecture](https://learn.github.com/well-architected/architecture/overview) | Where does execution happen? Who operates it? What fails or scales independently? | Runner hosting, external services, connectivity, lifecycle and recovery decisions. |

Review all five; select the relevant ones for each slide. Mark an unresolved decision
as unresolved rather than inventing a setting. Do not add a five-column checklist to
every diagram or force recommendations that do not fit the scenario.

## 2. Turn recommendations into a story

1. Establish the business goal, GitHub deployment model, repository visibility,
   audience, trust boundaries and constraints. Do not infer Enterprise Cloud,
   Enterprise Managed Users or private networking solely from a GitHub logo.
2. Consult the relevant principles and checklists, then the scenario recommendation.
   The [framework layers](https://learn.github.com/well-architected/overview/layers)
   explain how these sources fit together.
3. Keep a small session fact table: **decision | recommendation | rationale |
   trade-off | affected boundary | source | verification date**.
4. Verify capability and entitlement details with current GitHub Docs. A recommendation
   is not proof that a feature is available, enabled or appropriate for every account.
5. Draw the actual or explicitly proposed design. Attach a compact pillar label and
   a concrete trade-off to the relevant slide; retain ordinary source footers.
6. End with the decisions still needed and references. Do not fabricate assessment
   scores, maturity levels, certification badges, performance figures or guarantees.

## 3. Scenario starting points

| Scenario | Official recommendation | Useful decision to explain |
|----------|-------------------------|----------------------------|
| Delivery | [Effective CI](https://learn.github.com/well-architected/productivity/recommendations/effective-ci) | Balance fast feedback and compute usage; sequence actual dependencies rather than every job. |
| Shared automation | [Scaling Actions reusability](https://learn.github.com/well-architected/collaboration/recommendations/scaling-actions-reusability) | Standardize reusable workflows without hiding ownership or creating an unmaintained central bottleneck. |
| Workflow trust | [Securing Actions workflows](https://learn.github.com/well-architected/application-security/recommendations/actions-security) | Limit permissions and action dependencies; isolate untrusted changes from deployment credentials. |
| Self-hosted execution | [Deploying Actions Runner Controller](https://learn.github.com/well-architected/architecture/recommendations/deploying-actions-runner-controller) | Customization and network control come with responsibility for Kubernetes, images, capacity, isolation and recovery. |
| Private connectivity | [Private access from runners](https://learn.github.com/well-architected/architecture/recommendations/hosted-runner-private-networking) | Compare supported connectivity options; show the actual provider-specific prerequisites, not an automatic private link. |
| Enterprise design | [Governance and administration essentials](https://learn.github.com/well-architected/governance/recommendations/governance-administration-essentials) | Separate enterprise, organization, repository and team responsibilities; choose an identity model deliberately. |

For private/internal repositories, verify security product licensing as well as the
GitHub plan. Code scanning, dependency review and secret protection are distinct
capabilities, not a universal "security enabled" switch.

## 4. Architecture truth rules

- Enterprise and organization boxes are administrative boundaries, not VNets.
  Repository environments configure deployment rules; they do not host the app.
- Workflow definitions and reusable workflows live in repositories. Jobs execute
  on runners. Artifacts, package registries and runtime deployments are different.
- A GitHub-hosted runner is not customer-managed just because a connected network
  is customer-owned. For Azure private networking, distinguish the runner VM from
  its network interface; check the current documented topology.
- Self-hosted does not mean ephemeral or isolated. If proposing ARC, draw the
  customer-managed Kubernetes boundary and name the additional isolation controls.
  Runner groups control access; they are not network firewalls.
- Draw OIDC as configured trust plus token validation, not automatic access to all
  cloud resources. Keep permissions, environment rules and cloud authorization distinct.
- Keep personal-account and Enterprise Managed Users identity models separate.
  SSO, provisioning and team synchronization depend on the selected model and scope.
- Policies and rulesets only enforce their configured targets and rules. Show bypass
  handling and review responsibility; an audit stream is evidence, not prevention.
- Never infer autonomous merging, approval or remediation from Copilot, Actions,
  Dependabot or security icons. Label each product's verified role.

## 5. Source and visual boundaries

GitHub Learn supplies architectural reasoning. GitHub Docs supplies capability,
configuration and availability evidence. The GitHub Changelog supplies dated release
evidence. Primer and the Brand Toolkit govern appearance, not capability claims.

Use a footer with the relevant recommendation plus product documentation when a slide
contains both advice and product behavior. Check that GitHub Learn opens the intended
article: an HTTP 200 response may be only the application's shell.

The repository's delivery, runner and governance examples are illustrative Enterprise
Cloud designs. They do not describe this repository's deployed infrastructure.
