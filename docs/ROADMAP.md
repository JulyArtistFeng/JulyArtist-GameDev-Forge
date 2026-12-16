# Roadmap and milestone gates

## M0 — Product boundary
**Complete.** JulyArtist-GDD-Forge owns design and gdd-handoff/1. GameDev-Forge owns implementation/verification. Package remains unlicensed pending owner choice.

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
- Exit gate: green repository checks, repeated intended-host routing in fresh sessions against declared thresholds, independent review and at least one authorized real-project journey with visual/audio evidence.

## M3 — Engine adapters and automation
**Godot 4.7.2 fixture smoke verified on Ubuntu/Windows; full-project gate pending.** Core remains engine-neutral. The fixture checks exact binary identity, import, startup, SceneTree harness and negative preflight. Full private game, macOS, physical input, visual/audio, export, device and performance remain NOT ASSESSED until tested. Unity/Unreal deferred until justified.

## M4 — Agent coordination and real-project validation
**Deliberately deferred.** Add only a small coordinator and optional roles after Skills pass real projects. Independent review requires fresh context/worktree. Compare against single-agent baseline on completion time, regressions, rework, evidence quality, integration conflicts and player-journey outcome. No large fixed roster.

## Release gate
Do not call complete/production-ready until M2/M3 gates pass, real-project limitations are explicit and owner chooses a license. Alpha Skills may ship before Agent orchestration. A fixture validates tooling, not commercial game quality.
