---
name: game-loop
description: "Coordinates an approved game implementation through playable builds, newcomer playtests and bounded improvement passes. Use for full-game implementation or repeated end-to-end polish. Not for GDD authoring, one isolated bug fix or coding an engine frame loop."
---

# Game Loop

## Purpose
Turn an approved design and a real project into a game a player can launch, understand, enjoy and replay. This workflow owns implementation sequencing and experience iteration, not game-design authority.

## Required inputs
- A verified project baseline and current approved design handoff, preferably JulyArtist-GDD-Forge gdd-handoff/1.
- Target platforms, available build/runtime tools and device constraints.
- A bounded milestone or iteration budget. If none is given, state a small default budget.
- A player-facing quality target.

## Procedure
1. Confirm the handoff, project revision, engine/version and launch path. Return missing mechanics, art direction, narrative or scope decisions to JulyArtist-GDD-Forge/user.
2. Read the complete applicable design and amendments. Select a representative player journey, not merely a menu or isolated code path.
3. Build the smallest meaningful playable slice. Gameplay scope may be small, but a demo shown to players must preserve approved presentation quality: production-intent art and audio, coherent and reusable; disposable placeholders are internal-only.
4. Load only relevant specialists: asset-production, audio-design, game-feel, game-ui-ux, technical-art, implementation, test-engineering and gameplay-verification.
5. Launch from a clean start and play with ordinary controls. Try newcomer, late/missed input, failure/retry and second-session paths where relevant. Do not rely only on perfect scripted input.
6. Keep an iteration log: one experience hypothesis, change, exact build/revision, route replayed, observations, evidence and keep/revert decision.
7. Fix broken progression, lost state, confusing feedback and unrecoverable failures before cosmetic polish. Then improve the highest-impact issue supported by observation.
8. Stop when budget and acceptance are met and a fresh review finds no meaningful next improvement.
9. Launch the final deliverable from a clean start. Report controls, objective, what was actually played, passes used, build identity, evidence and unassessed dimensions.

## Output
A playable milestone, iteration log, linked task/design IDs, runtime/visual/audio evidence actually captured, retained/reverted changes and blockers.

## Boundaries
- Do not author or replace the GDD or silently change approved rules.
- A screenshot is not a playtest. A headless run is not a visual/audio review.
- Never call a demo player-ready with knowingly disposable art, placeholder music or unreviewed critical presentation.
- If launch/play is unavailable, mark the player journey BLOCKED or NOT ASSESSED.
