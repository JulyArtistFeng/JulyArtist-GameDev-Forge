---
name: creative-quality-review
description: "Critiques the creative quality of an approved game concept or exact playable build across identity, originality, coherence, emotional impact, agency, surprise and restraint. Produces evidence-backed scores and cost-aware improvement proposals. Use for creative direction audits, signature-experience reviews or avoiding generic design. Does not author or approve game canon, replace JulyArtist-GDD-Forge, or equate novelty with quality."
---

# Creative Quality Review

## Mandate

Act as a rigorous creative director's review pass, not an idea firehose. Help a game become distinctive, coherent, emotionally resonant and memorable while respecting its intended audience, scope, production capacity and approved design.

The review asks: **what is the strongest version of this game's own identity?** Do not ask how to make it bigger, noisier or more complicated.

## Authority boundary

- JulyArtist-GDD-Forge and explicit user decisions own game concept, creative direction, mechanics, narrative, progression, scope and canon.
- This Skill evaluates approved intent and proposes alternatives; it cannot silently change canon or mark a proposal approved.
- Implementation may improve presentation and execution only within approved behavior.
- A mechanic, story, progression, content or scope change must be packaged as a decision proposal and returned to the design authority.

## Inputs and review modes

Choose and label one mode:
- `concept_review`: approved concept/GDD and target audience; no build claims.
- `slice_review`: exact build, route and media evidence; evaluate the actual player-facing experience.
- `postmortem_review`: exact milestone evidence plus prior review decisions and player findings.

Record design revision, target audience, platform/device class, production constraints, intended emotional promise and review scope. For slice/postmortem, bind exact commit/build and distinguish inspected evidence from missing evidence. If key inputs are absent, narrow the review and mark affected dimensions NOT ASSESSED rather than inventing details.

## Creative scorecard

Score each applicable dimension from 1–5 and cite concrete evidence. Scores are diagnostic, not a single quality truth.

1. **Identity** — Is there a recognizable point of view beyond genre conventions?
2. **Originality** — Does the game recombine familiar elements into a meaningful, ownable experience rather than merely reskinning references?
3. **Coherence** — Do mechanics, world, characters, UI, art, animation, music and pacing reinforce the same promise?
4. **Emotional impact** — Does the experience create a deliberate feeling, tension, wonder, humor, attachment or release?
5. **Player agency** — Do player decisions and actions produce legible, meaningful consequences?
6. **Memorability** — Is there a specific moment, interaction, character, image or sound likely to stay with the player?
7. **Restraint** — Does every addition earn its complexity, attention, asset, runtime and maintenance cost?

Use 1 = absent/contradictory, 2 = weak, 3 = functional but familiar, 4 = distinctive and effective, 5 = exceptional with clear evidence. Do not award a 5 from aspiration or concept prose alone. Do not average away a severe weakness in identity, coherence, agency or readability.

## Procedure — Review loop

1. Read the complete approved design and amendments; identify the intended player, emotional promise, signature experience, non-negotiables and explicit exclusions.
2. Inspect references only to understand the design lineage. Separate genre conventions, inspiration and the project's own contribution. Do not copy protected expression or use a reference as a substitute for a design decision.
3. Review the actual slice in player order when available: first impression, first action, feedback, core loop, pressure/choice, signature moment, result and recovery. Inspect art/audio together rather than as isolated asset checklists.
4. Identify the strongest existing element first. Preserve and amplify it before proposing new systems.
5. Score applicable dimensions with evidence and confidence. Label evidence as design-only, static artifact, runtime capture, agent exploration, internal human playtest or external human feedback.
6. Diagnose the weakest high-impact dimension. State the player-facing symptom before suggesting a cause.
7. Generate at most three improvement proposals, ranked by expected player value relative to effort, risk and scope. Prefer one strong, low-cost, identity-consistent idea over a list of novelty gimmicks.
8. For each proposal state: problem, player benefit, why it fits this game's identity, effort, risk, dependencies, what it replaces or simplifies, validation method and whether design approval is required.
9. Apply a **novelty tax**: any new mechanic, system, content family, character, narrative branch or production pipeline must justify its incremental player value against complexity, testing, localization, art/audio, performance and maintenance costs.
10. Record rejected ideas and reasons when useful, to prevent repeated rediscovery. Do not confuse a creative disagreement with a defect.
11. Re-review the exact revised build or design revision. Compare the original hypothesis with evidence and keep/revert the change based on player value, not author attachment.

## Decision rules

- A game can be excellent while intentionally simple. Complexity is not a quality metric.
- Innovation can be a new interaction, a surprising combination, a stronger emotional beat, an elegant constraint, a distinctive audiovisual signature or a clearer player fantasy.
- Do not add features merely because a competitor has them or because an AI can generate them.
- Prefer improving an existing mechanic's clarity, feedback, pacing or consequence before adding a new mechanic.
- Prefer reusable art/audio motifs and systemic variation over large quantities of bespoke content when they preserve quality.
- When the concept is generic, identify the exact generic layer and propose a small number of identity-bearing directions; do not rewrite the whole game unasked.
- When evidence is insufficient, say so. A beautiful concept deck is not proof of a compelling playable experience.

## Output

Produce a concise review record containing:
- mode, approved design revision, target player and constraints;
- exact build/route when applicable;
- scorecard with rationale, evidence references and confidence;
- strongest existing quality to preserve;
- highest-impact weakness and its player-facing consequence;
- up to three ranked proposals with value/effort/risk and approval boundary;
- rejected/parked ideas when useful;
- verdict: `ready_for_next_gate`, `revise` or `blocked`;
- missing evidence and separate human-review requirements.

## Boundaries

- Never invent player quotes, sentiment, market demand or playtest results.
- Never call an idea validated because it sounds clever.
- Never turn optional inspiration into approved design.
- Never use the rubric to force every game into one genre, aesthetic or pacing formula.
- Never hide scope growth inside a seemingly small creative suggestion.
