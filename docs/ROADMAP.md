# Roadmap and milestone gates

## M0 — Product boundary
**Complete.** JulyArtist-GDD-Forge owns design and gdd-handoff/1. GameDev-Forge owns implementation/verification. Original repository materials are licensed under MIT; third-party materials retain their own terms.

## M1 — Product requirements and quality system
**Complete for the current alpha scope.** The repository maintains its own product requirements, focused Skills, executable contracts, regression tests, quality gates and evidence-based validation. Continue improving these against real project outcomes.

## M2 — Core execution and production Skills
**0.4.0-alpha implementation included; exit gate open.**
- Seven original execution Skills retained.
- Nine specialists added: game-loop, asset-production, audio-design, game-feel, technical-art, game-ui-ux, architecture-review, test-engineering and independent-review.
- Root router covers 16 child Skills with 32 positive/negative static cases in the 0.4.0 baseline.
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

## M2.2 — Production orchestration and project continuity
**Repository implementation and CI complete; real-host orchestration gate open.**
- Added one top-level production orchestrator that sequences the complete lifecycle while preserving JulyArtist-GDD-Forge design authority.
- Added persistent `gamedev-project-state/1`, dry-run-first bootstrap and gate-dependency validation.
- Added a signature-experience standard for the first impression, first interaction, short core loop and one memorable moment.
- Added a conditional small-team protocol; real parallel execution requires isolated contexts and worktrees. Single-agent remains the default.
- Added three end-to-end benchmark cases and a controlled comparison protocol for new-project slices, existing-project takeover and presentation-first upgrades. No host/model benchmark has yet been run.
- Added 38 static routing cases across 18 child Skills, including positive and negative host-capability routing cases. Intended-host routing has not yet been run.
- Exit gate: validate bootstrap on clean and existing projects, run the 38-case suite in fresh intended-host sessions, and demonstrate one real-project milestone with exact runtime, visual/audio and human-review evidence.

## M2.3 — Host capability routing and runnable showcase
**Repository contracts and browser-verifiable sample implemented; intended-host/provider and human-quality gates open.**
- Added `host-capability-routing` to discover actual tools, installed specialist Skills and exact action schemas without assuming providers.
- Added `gamedev-host-capabilities/1`, example snapshot and validator; capability states distinguish discovery from runtime and human verification.
- Added LUMENFALL, a compact original browser game with a complete keyboard-driven objective route, signature reveal, ending/retry and mobile touch controls.
- Added a Playwright desktop/mobile Chromium browser smoke suite covering the keyboard-driven win route, pause/resume, touch movement, browser errors and unexpected external requests.
- Exit gate: green CI on the full branch (including capability-registry validation), intended-host routing evaluation, human art/audio/listening review, external player feedback and a separately authorized public demo deployment.

## M2.4 — Visual review and exploratory playtesting
**Skill workflows and static routing coverage added; real-project evidence gates remain open.**
- Added `visual-review` for matched target/runtime capture inspection, measurable drift triage, bounded repair and exact-build recheck.
- Added `exploratory-playtesting` to distinguish agent exploration, internal playtests and external human sessions; capture routes, friction, recoveries and reproducible findings.
- Added positive/negative routing cases for both Skills and metadata required by the Skill audit.
- Existing `visual-targets/1` and `visual-review/1` sidecars remain the machine-checkable exchange format; no duplicate visual schema is introduced.
- Exit gate: fresh-host routing evaluation, one authorized real-project visual review with exact-build captures, and one honestly labeled exploratory session with replayable findings. Human art approval and external participant evidence remain separate.

## M2.5 — Creative quality and originality review
**Repository implementation and exact-head CI verified; real-project and human-quality gates remain open.**
- Added `creative-quality-review` to assess identity, originality, coherence, emotional impact, player agency, memorability and restraint against approved intent.
- Added a strict `creative-quality-review/1` record, example, validator and regression tests; limits recommendations to three and requires value/effort/risk, identity fit, simplification trade-off and validation method.
- Added explicit novelty-tax guidance: new systems must justify player value against production, testing, localization, performance and maintenance cost.
- Creative review cannot author or approve canon. Design changes return to JulyArtist-GDD-Forge/user; implementation-only polish must preserve approved behavior.
- Added positive/negative routing cases. The combined M2.4–M2.6 exact executable head passed the full 5-job CI matrix; see the exact-head evidence in `docs/VALIDATION_REPORT.md`.
- Exit gate: fresh-host routing evaluation and a human-adjudicated review of one real project/build. AI rubric output is not a substitute for player feedback or commercial sign-off.

## M2.6 — Cross-pack content integrity
**Normalized inventory contract, deterministic validator and Skill added; exact-head CI verified; real-project adapter and data-pack gates remain open.**
- Added `content-integrity` to audit stable IDs, source provenance, required/optional references, explicitly acyclic dependency relations, locale key parity and asset ownership/registry links.
- Added `content-integrity-input/1` schema, synthetic example, deterministic validator and regression tests. Project-specific extractors remain responsible for mapping native game data to the normalized inventory. The validator can optionally verify actual source bytes and SHA-256 values against a supplied project root, with root-containment checks.
- Rules are project-owned: the validator does not assume every relationship is acyclic, every asset must be used, or every reference is mandatory.
- Added positive/negative routing cases and updated the root router, README and Skill counts.
- Exit gate: validate a real project adapter and content pack, demonstrate source-bound findings and verify no unintended ID/save migration. Current synthetic fixture does not establish real-game content integrity.

## M2.6.1 — Source-byte provenance verification
**Merged and exact-head/main CI verified; project-specific source adapter validation remains open.**
- Added optional source-root byte verification to content integrity: actual SHA-256 checks, root containment, symlink escape rejection, missing/non-file rejection and explicit VERIFIED/NOT_REQUESTED reporting.
- Added regression coverage for valid source bytes, hash mismatch, missing source and symlink escape.
- PR #3 merged into main. Feature and main CI both passed; see `docs/VALIDATION_REPORT.md`.
- Exit gate: use a project-specific extractor against a real content pack and preserve its existing source-of-truth validators. Do not claim a real project pack was verified by the synthetic fixture.

## M3 — Engine adapters and automation
**Godot 4.7.2 fixture smoke verified on Ubuntu/Windows; full-project gate pending.** Core remains engine-neutral. The fixture checks exact binary identity, import, startup, SceneTree harness and negative preflight. Full private game, macOS, physical input, visual/audio, export, device and performance remain NOT ASSESSED until tested. Unity/Unreal deferred until justified.

## M3.1 — Project baseline and worktree safety
**Merged into main; exact-head and merge-commit CI verified.**
- Added read-only `scripts/audit_project_baseline.py` and `gamedev-project-baseline/1` schema.
- Captures exact local HEAD, branch/upstream/default-branch hint, staged/unstaged/untracked/conflicted paths, active Git operations, registered worktrees, engine markers, instructions, CI workflows, test entrypoints, manifests and common asset roots.
- Dirty trees, conflicts, active merge/rebase/cherry-pick/revert/bisect operations, missing Git or failed worktree inventory block task-worktree creation. `can_edit_in_place` is always false.
- Added `docs/PROJECT_BASELINE_PROTOCOL.md` and regression tests for clean/dirty repositories, active rebase, existing worktrees, read-only behavior and non-Git directories.
- PR #4 merged. Feature-head CI [49874022474](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49874022474) and main merge CI [49874331963](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49874331963) both passed 5/5 jobs. The Python suite ran 151 tests per OS/Python matrix job; browser smoke ran 3 passed and 3 skipped.
- Scope is local Git/filesystem discovery plus synthetic test repositories. The tool does not inspect remote PRs, run an engine, authenticate assets or authorize in-place edits. A real-project local invocation remains a separate evidence gate.

## M3.2 — Verification evidence ledger
- [Verify task evidence](VERIFICATION_LEDGER.md) against the expected commit and build digest. Check artifact and input bytes for every record and report coverage per acceptance criterion.
- Require a separate runtime review before gameplay sign-off. Synthetic checks cover file integrity only.

## M3.3 — Lumenfall browser evidence
- Bind the three named Chromium routes to the tested checkout. Verify the exact browser files and retain a [replayable ledger](VERIFICATION_LEDGER.md) in CI diagnostics.

## M3.4 — Browser failure diagnosis and recovery checks
- Identify missing, failed, duplicated, excluded and retried routes. [Compare retained evidence](VERIFICATION_LEDGER.md) after an implementation change. An observed recovery does not prove the cause.

## M3.5 — Bounded regression repair
- [Run a single-block repair search](REPAIR_AND_BUILD.md) and require a unique passing candidate plus an independent replay. Broader code synthesis remains open.

## M3.6 — Godot project pack
- Import an exact Git tree, launch it and replay the exported PCK without the source copy. The opt-in test uses an isolated Linux fixture. A full production project and native exports remain open.

## M3.7 and M3.8 — Presentation evidence and performance sampling
- Capture game frames and master audio, and measure browser frame intervals and JS heap usage. Asset generation, human reviews, optimization and target hardware validation remain open.

## M3.9 — Project checkpoints
- Save and verify committed state, evidence and outstanding work. Reopen a previous checkpoint in a detached worktree. Long-running autonomous execution still requires host validation.

## M4 — Agent coordination and real-project validation
**Repository implementation and bounded pilot complete; production-grade validation remains open.** The merged M4 work adds scoped delivery, review snapshots, deterministic serial/concurrent build replay, a paired Tideway takeover pilot, blind AI review records and multi-step redo. The default remains one accountable orchestrator; specialist parallelism is conditional on real host support for isolated contexts and worktrees.

The pilot is deliberately narrow and does not establish broad agent superiority, secure isolation on every host, human-independent review quality or production readiness. Follow-up requires repeated independent benchmarks on materially different projects, full coordination/rework cost accounting, real host isolation and recovery tests, human visual/audio review and physical-device validation. See [M4 pilot report](M4_PILOT_REPORT.md) and [coordination protocol](COORDINATION.md).

## Consolidated alpha release

The `0.7.0-alpha` line consolidates the merged repository capabilities through M4. It does not close the remaining real-project, intended-host, human-review or physical-device gates. The previous `0.6.0-alpha` tag remains immutable historical evidence.

## Release gate
Do not call complete/production-ready until M2/M3 gates pass, real-project limitations are explicit and original repository license and third-party rights are reviewed. Alpha Skills may ship before Agent orchestration. A fixture validates tooling, not commercial game quality.

CI is verification-only and must never publish a tag, release, package or demo deployment as a side effect of a push or test pass. Release preparation follows [Release Process](RELEASE_PROCESS.md): exact-commit checks, explicit maintainer initiation, rights/license review, artifact verification and rollback notes. No release is implied by green CI.

## Independent review handoff

The [offline Lumenfall review](VISUAL_VALIDATION.md#lumenfall-runtime-review) binds a reviewer's findings to captured screens and audio for one build. The operator can pass the packet to a separate reviewer without sharing write access. This demonstrates evidence transfer only. Actual independent review, device coverage and comparisons with single-agent execution remain open.

### Review follow-up

[Convert findings to tasks and compare review rounds](VISUAL_VALIDATION.md#turn-findings-into-tasks). Evidence remains linked to each build. Conflicts and unassessed items stay open. This is sequential review support. Fresh-context independence, parallel host isolation and real-device testing remain unverified.

### M4.1 — Scoped delivery and replay

[Prepare scoped tasks and check the review snapshot](COORDINATION.md). The browser job compares serial and concurrent builds of Tideway and Studio against the played files. These are deterministic builders. The M2/M3 exit conditions, real isolated agent trials and independent review are tracked separately.

### M3.10 — Playable Godot project

[Build Tideway and replay the exported project](TIDEWAY_GODOT.md) from the same brief as its browser version. The installed-engine test covers eight stages through the game input handler in source and PCK. Visual review, actual device input and listening are separate checks.

### M4.2 — Existing game pilot

[Three paired Tideway submissions](../evals/tideway-pilot/README.md) compare direct and split ownership in fresh model contexts, followed by two blind AI reviews and browser replay. The first narrow pilot is implemented. The same-host file boundary is cooperative. This does not close the real-project, human, device or production gates.
