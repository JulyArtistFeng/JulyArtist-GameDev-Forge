# Roadmap and milestone gates

## M0 — Product boundary
**Complete.** JulyArtist-GDD-Forge owns design and gdd-handoff/1. GameDev-Forge owns implementation/verification. Original repository materials are licensed under MIT; third-party materials retain their own terms.

## M1 — Product requirements and quality system
**Complete for the current alpha scope.** The repository maintains its own product requirements, focused Skills, executable contracts, regression tests, quality gates and evidence-based validation. Continue improving these against real project outcomes.

## M2 — Core execution and production Skills
**0.4.0-alpha implementation included; exit gate open.**
- Seven original execution Skills retained.
- Nine specialists added: game-loop, asset-production, audio-design, game-feel, technical-art, game-ui-ux, architecture-review, test-engineering and independent-review.
- Root router covers 16 child Skills with 32 positive/negative static cases.
- Added intended-host routing evaluation protocol, CSV result template and human-adjudicated scoring tool. No model benchmark has been run yet.
- game-art-manifest/1 and game-audio-manifest/1 schemas, candidate examples and validator added.
- Player-facing demos require reusable production-intent art/audio; internal greybox remains separate.
- Art/audio-first production gates now define visual/audio bibles, golden samples, presentation-first slice, pipeline lock and the content-scale stop/go decision.
- Exit gate: green repository checks, repeated intended-host routing in fresh sessions against declared thresholds, independent review and at least one authorized real-project journey with visual/audio evidence.

## M2.1 — Art/audio-first production quality
**Workflow specified; real-project quality validation pending.**
- Visual and audio production bibles are required before asset/cue batch production.
- Golden samples must be approved in the actual game before content families scale.
- Reusable visual and audio production bible templates and a build-bound gate review template are provided.
- A small presentation-first playable slice must pass matched visual review and real listening review.
- Reusable asset/import and music/SFX/mix pipelines, budgets and manifests must be locked before content expansion.
- Final commercial-intent sign-off requires human review; AI-only self-review remains NOT ASSESSED.
- Exit gate: one authorized real-project slice passes the visual/audio scorecards on named target hardware with exact build and asset evidence.

## M2.1/M2.2 — Production workflow and orchestration
**0.5.0-alpha implementation included on the stacked upgrade branch; real-host and real-project gates remain open.**
- 18 Skills total (root + 17 child Skills), 38 static positive/negative routing cases across 18 child Skills.
- CI at `7a866e03a3921fa501dc842cb9189905c53fc787`: 5/5 jobs PASS; 105 Python unit tests per matrix job; Lumenfall browser run reported 3 passed and 3 skipped (desktop/mobile Chromium projects).
- Static coverage and CI validate repository contracts, not real model routing, human quality, full game behavior or target-device performance.

## M3 — Engine adapters and automation
**Godot 4.7.2 fixture smoke verified on Ubuntu/Windows; full-project gate pending.** Core remains engine-neutral. The fixture checks exact binary identity, import, startup, SceneTree harness and negative preflight. Full private game, macOS, physical input, visual/audio, export, device and performance remain NOT ASSESSED until tested. Unity/Unreal deferred until justified.

## M4 — Agent coordination and real-project validation
**Single orchestrator implemented; true multi-agent execution remains conditional and unverified.** Add only a small coordinator and optional roles after Skills pass real projects. Independent review requires fresh context/worktree. Compare against single-agent baseline on completion time, regressions, rework, evidence quality, integration conflicts and player-journey outcome. No large fixed roster.

## Release gate
Do not call complete/production-ready until M2/M3 gates pass, real-project limitations are explicit and license and third-party rights are reviewed. Alpha Skills may ship before Agent orchestration. A fixture validates tooling, not commercial game quality.
