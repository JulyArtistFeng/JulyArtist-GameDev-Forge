---
name: game-loop
description: "Coordinates approved game implementation through presentation-first playable milestones, real player journeys and bounded improvement passes. Use for full-game implementation or repeated end-to-end polish. Not for GDD authoring, one isolated bug fix or coding an engine frame loop."
---

# Game Loop

## Purpose

Turn an approved design and a real project into a game a player can launch, understand, enjoy and replay. Own implementation sequencing and experience iteration, not game-design authority. For commercial-intent projects, establish the visual and audio production system before scaling content.

## Required inputs

- A verified project baseline and current approved design handoff, preferably JulyArtist-GDD-Forge `gdd-handoff/1`.
- Target platforms, available build/runtime tools and device constraints.
- A bounded milestone or iteration budget. If none is given, state a small default budget.
- A player-facing quality target and the current art/audio gate status.

## Procedure

1. Confirm the handoff, project revision, engine/version and launch path. Return missing mechanics, art direction, narrative or scope decisions to JulyArtist-GDD-Forge/user.
2. Read the complete applicable design and amendments. Select one representative player journey, not merely a menu or isolated code path.
3. Before content expansion, follow `docs/ART_AUDIO_FIRST_PRODUCTION.md`: establish the visual and audio production bibles, approve golden samples, build a small presentation-first slice, validate it in-game and lock reusable pipelines. Load `asset-production` and `audio-design` for their respective work.
4. Keep the first slice deliberately small. It must demonstrate production-intent art and audio: the intended art, UI, animation, music, ambience and critical SFX together in a real playable route. A mechanic-only greybox is internal evidence, not a player-ready milestone and not permission to scale content.
5. Do not begin broad character, environment, quest, level or soundtrack production until Gates 0–4 in the art/audio-first pipeline pass. Record any blocker and continue only independent engineering work that will not multiply rework.
6. Once the gate passes, expand one content family at a time using approved samples, templates, manifests and budgets. Run automated validation on every batch and visual/listening checks on representative and high-risk outputs.
7. Launch from a clean start and play with ordinary controls. Try newcomer, late/missed input, failure/retry and second-session paths where relevant. Do not rely only on perfect scripted input.
8. Keep an iteration log: one experience hypothesis, change, exact build/revision, route replayed, observations, evidence and keep/revert decision.
9. Fix broken progression, lost state, confusing feedback and unrecoverable failures before cosmetic polish. Then improve the highest-impact issue supported by observation.
10. Stop when budget and acceptance are met and a fresh review finds no meaningful next improvement. Launch the final deliverable from a clean start and report controls, objective, what was actually played, build identity, evidence and unassessed dimensions.

## Output

A playable milestone, art/audio gate status, production bibles, approved golden samples, reusable pipelines, iteration log, linked task/design IDs, runtime/visual/audio evidence actually captured, retained/reverted changes and blockers.

## Boundaries

- Do not author or replace the GDD or silently change approved rules.
- A screenshot is not a playtest. A headless run is not a visual/audio review.
- Never call a demo player-ready with knowingly disposable art, placeholder music or unreviewed critical presentation.
- Never expand content around an unapproved or unstable art/audio direction.
- If launch/play/listening is unavailable, mark the relevant journey or review BLOCKED / NOT ASSESSED.
