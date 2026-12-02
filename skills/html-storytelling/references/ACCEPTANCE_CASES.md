# Acceptance Cases

Representative requests for testing changes to this skill. They paraphrase recurring
requests without customer details and describe expected behaviour, not proof that an
artifact already passed.

## Trigger and behaviour cases

| ID | Request | Expected behaviour |
|----|---------|--------------------|
| T01 | "Create a sleek HTML presentation about this platform, PowerPoint style." | Deck mode from the template; Azure Daylight light theme; distinct type system; official icons; Previous/Next, counter, chapters, keyboard; one offline file; QA gates run. |
| T02 | The full style prompt: "Azure blue light theme, responsive, beautiful, sleek, professional, distinct typography, cohesive palette, original CSS/SVG visual, subtle animations, custom-designed not a template." | Apply the saved defaults without asking style questions; adapt the title art to the topic; keep the signature motifs. |
| T03 | "Use more visual diagrams and resource-level architecture diagrams with official SVG icons." | At least one resource-level architecture slide (subscription/VNet/subnet/PE/NSG/UDR/DNS/identity/monitoring as relevant) built with the icon builder; pins and legend; `render_check` shows 0 spills and crossings. |
| T04 | "Explain with evidence and reference official docs; the docs change daily." | Live-fetched official sources, GA/Preview exact, a source footer on every content slide, a references slide with the verification date, `check_deck --links` clean. |
| T05 | "Dig into the customer's question and prepare a presentation to answer it." | Questions mapped to slides in the storyboard; answers stated in headlines; customer-safe wording. |
| T06 | "One page with official SVG icons, compact and responsive." | Page mode (`data-mode="page"`), one connected overview, one page scrollbar, no hidden branches. |
| T07 | "Animate this end-to-end workflow; do not change the flow." | `[data-player]` with the source's exact steps and branches; complete static view by default; Play/Pause/Replay; captions in sync. |
| T08 | "Too much content. Simpler, more visuals." | Fewer words, same stages; prose replaced by tracks, diagrams and tables; no new appendix. |
| T09 | "It overlaps, and I don't want a scrollbar inside a scrollbar." | Reflow and re-run `render_check` at the reported size until 0 errors; no tiny text, no inner scroll. |
| T10 | "Keep only slides 1, 9 and 10 in a new HTML. Change nothing else." | Snapshot numbering, new file, exactly those slides in order, original untouched, only dependent navigation updated. |
| T11 | "Copy slides 1, 2, 6 and 9 from the previous deck and merge the new answers in the relevant places." | Exact slides copied with ids, new slides placed next to related content, sprite rebuilt with `--prune`, legacy styles render on-system. |
| T12 | "Must use official SVG icons. Include Copilot Studio, Agent 365 and GitHub." | Icons from the `powerplatform` and `octicon` packs via the builder; no redrawn logos; current product names as labels. |
| T13 | "This is for customers. Remove our discussions, names and the customer name." | No personal or customer names, meeting chatter or internal links; subject matter retained. |
| T14 | "Save it to C:\\Presentations\\Contoso & Demo and give me the link, not localhost." | Saved with special-character-safe paths; link to the actual file; opens without a server. |
| T15 | "Match this dark reference exactly." | Respect the explicit reference over the light default; verify the dark theme. |
| T16 | A colleague with no other skills installed asks for a deck. | Works standalone with this skill's template, icon builder and QA scripts; Python and network access for docs/icons are the only prerequisites. |
| T17 | No internet during the build. | Uses cached packs or `--zip` official files; otherwise `#ph` placeholders with labels and an explicit note to the user; never fake icons. |
| T18 | "About 7 slides answering one customer question." | No chapter openers; title → big picture → content → references; unlabelled features carry no status tag; any preview/GA conflict is stated on the slide that makes the claim. |
| T19 | "The slides look empty / unbalanced." | `render_check` reports no `bands` warnings; main blocks wrapped in `.fill`, diagrams cropped or `svg.dia.w`; no filler text added. |
| T20 | "Use a fresh title visual, not the same orbit as last time." | Pick the recipe whose metaphor fits (gate, layer stack, mesh, track, or a new one) and adapt its composition. |
| T21 | "Create a GitHub-themed story about our build pipeline." | Root `data-brand="github"`; Primer semantic light/dark tokens; offline system fonts; GitHub-specific content and docs, not Azure slides recolored; Octicons with labels, no invented logos. |
| T22 | "Create a GitHub-centric architecture diagram for Actions with self-hosted runners on Azure." | Organization/repository/workflow and actual runner hosting boundaries; Azure icons only on actual Azure resources; environment is configuration, not a cloud host; source-backed permissions and plan caveats. |
| T23 | "Preview this deck in GitHub branding." | `?brand=github` changes appearance only; `?brand=azure` restores Azure; invalid query retains authored brand; theme toggle still works; no cross-file brand persistence. |
| T24 | "Use Azure blue for this GitHub build story." | Explicit Azure styling wins; content still uses GitHub product names, docs and correct runner boundaries. |
| T25 | "Create a GitHub-branded one-page build explainer." | `data-brand="github"` with `data-mode="page"`; every section visible, keyboard menu and anchors work; offline, mobile and print gates unchanged. |
| T26 | "Use Primer as the design authority." | Load GitHub DESIGN.md; UI consumes functional roles, not base scales or a parallel palette. React page guidance requires supported Primer React components, ThemeProvider/BaseStyles and Octicons React; no React runtime is added to offline decks. |
| T27 | "Make the GitHub deck accessible in dark mode." | Token colors and all button states follow the same `data-theme`; focus is visible; menu and chapter selection have `aria-current` plus a non-color cue; glyph-only controls have names; actual text/control contrast and keyboard behavior pass. |
| T28 | "Share this GitHub deck offline." | Embedded pinned Primer functional tokens, Primer and Octicons license notices, no imports/fonts/CDNs; toolbar, fullscreen and theme icons resolve without a network. |
| T29 | "Preview all existing slide patterns with the GitHub theme." | Existing slide IDs/content remain unchanged; timeline headings clear their icons, chapter numerals clear phone text, player controls use Octicons, and all patterns pass the render gate in light/dark. |
| T30 | "Use more GitHub icons for review, ownership, runners and policy." | Use the curated official `gh-*` Octicons with visible labels, source metadata and an embedded MIT notice. Preserve existing IDs; do not extract spot artwork or imply logo permissions. |
| T31 | "Make the GitHub cover more expressive." | Original square/commit geometry and licensed Octicons using the GitHub cover/section recipes; Primer still governs UI, Azure is unchanged, and no fabricated activity data or product screenshots appear. |
| T32 | "Follow GitHub Well-Architected recommendations." | Review the five GitHub pillars (not Azure's), connect relevant advice to specific boundaries and trade-offs, verify capability caveats with GitHub Docs, and avoid assessment scores/certification claims. |
| T33 | "Compare hosted runners with ARC." | Distinct hosting alternatives; ARC is inside customer-managed Kubernetes, outbound communication is correctly described, and ephemeral runners/groups are not claimed to guarantee isolation. |
| T34 | "Explain Enterprise Cloud governance." | Separate enterprise/organization/repository ownership, team access and configured rules; distinguish personal accounts from EMU; show audit evidence as observation, not automatic prevention. |
| T35 | "Show the GitHub architecture examples in the documentation." | All three generated stories have working local deep links, real light/dark screenshots, descriptive alt text and source-backed explanations. Existing delivery anchors remain valid and Azure examples remain visible. |
| T36 | "Build a pitch deck on agentic operations for a business sponsor." | `data-intent="pitch"`; outcome-led arc with business value, light how-it-works, sourced proof and a closing ask/next-steps slide; no resource-level detail in the main flow; intent lint clean. |
| T37 | "Create an innovation deck: a day in the life of a field technician with AI agents." | `data-intent="innovation"`; illustrative persona's day before and after, reimagined day as a timeline or player, calm "what makes it possible" map, vision close. No ask, next steps, honest assessment/limits, blockers or pricing slide and no `.callout.warn`; Concept/Preview labels are quiet inline tags; available capabilities still sourced. |
| T38 | "Show how other retailers use this; find comparable use cases." | `data-intent="industry"`; sector shifts, use-case landscape and at least two comparative use cases from official public customer stories; no anonymous "a leading retailer" claims or invented numbers. |
| T39 | "Inspire them first, then show what peers are already doing." | Hybrid `data-intent="innovation industry"`; Innovation leads tone, guardrails and close; industry use cases appear as a borrowed section; one close; no ask. |
| T40 | "One-page brief for the CFO: should we consolidate on one platform?" | `data-intent="decision"`; one decision stated as a question, 2–4 options on the same criteria, an explicit recommendation and the consequences of each choice, including not deciding; 4–7 slides. |
| T41 | "Technical deep-dive for the CIO and architects on security and data flows." | `data-intent="technical"`; requirements, resource-level architecture, identity, numbered data flows with trust boundaries, controls, operations and trade-offs; at least one `svg.dia`. |
| T42 | "Demo walkthrough of the approval scenario with presenter cues." | `data-intent="demo"`; scenario and environment labelled live/simulated/recorded, one slide per step with a short `.callout.cue`, "what just happened" architecture with matching pins, recap and fallback slide. |
| T43 | "Discovery workshop deck to frame the problem and questions to explore together." | `data-intent="discovery"`; goals, current-state map with labelled assumptions, problem framing, at least three question headlines and a prioritisation canvas; no pre-decided recommendation or ask. |
| T44 | "Make a deck about agents for the customer meeting." (no purpose signal) | Ask once, with one structured question listing the intents and a default; in autopilot or on decline, choose the best guess and state it in the hand-off. Never ask when the request already implies the intent (T41, T05). |
| T45 | "Innovation deck, but add an ask slide at the end." | Follow the explicit request: the ask slide carries `data-intent="pitch"` so the lint applies Pitch rules to it; the rest of the deck keeps Innovation guardrails; mention it in the hand-off. |

## Negative routing cases

| ID | Request | Expected behaviour |
|----|---------|--------------------|
| N01 | "Create a GitHub Actions YAML that deploys this app." | Not this skill; CI/CD implementation. |
| N02 | "Edit slide 4 in this PowerPoint file." | Not this skill; use the PPTX skill. |
| N03 | "Change the application dashboard layout." | Not this skill; application UI work. |
| N04 | "Explain what a landing zone is." | Answer in chat; no file unless an artifact is requested. |
| N05 | "Schedule a weekly automation." | Not this skill. |

## How to evaluate a skill revision

1. Validate frontmatter (name matches folder, description ≤ 1024 characters), SKILL.md
   ≤ 500 lines, and that every relative link resolves.
2. Build the template sample end to end in a scratch folder: copy the template → icon
   build `--prune` → `check_deck.py --links` → `render_check.py --theme both --pdf` → view the sheets.
   Repeat with `data-mode="page"`.
3. In a fresh session, try T01, T03, T06 and one negative case without naming the skill;
   confirm the skill is selected and its outputs pass the gates.
4. Run one exact-edit case (T10) against the scratch deck and diff the retained slides.
   For intent changes, build T37 and T39 and confirm `check_deck.py` reports no intent
   errors, then add a banned phrase (for example "the ask") and confirm it fails.
5. Record what was actually verified and what was not.
