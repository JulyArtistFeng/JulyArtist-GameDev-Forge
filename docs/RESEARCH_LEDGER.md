# Research ledger · selective distillation

**Historical snapshot:** 2026-12-15. The first research table is preserved below as a historical record; its star counts and upstream SHAs must not be read as current metadata.

# Research ledger · initial selective distillation

**Snapshot date:** 2026-12-15. Star counts below are repository metadata snapshots, not quality scores or proof of effectiveness. Each repository was inspected at the recorded default-branch commit. The project adopts transferable methods only; it does not copy source code, Skill prose, agent personas, prompts, templates, art, audio, or model weights.

| Source | Snapshot | License | Relevant evidence inspected | Methods selected for original adaptation | Rejected / not adopted |
|---|---:|---|---|---|---|
| [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 43,281 stars; 49 agents / 75 workflow Skills in repository description; commit `abc0de79d6ceb0b5d7aa693945849b3937afbe6a` | MIT | `start`, `prototype`, `vertical-slice`, `create-epics`, `create-stories`, `architecture-review`, `code-review`, `qa-plan`, `regression-suite`, `perf-profile`; agent roster, hooks, gates and workflow catalog | One coordinator with task-specific specialist lenses; explicit workflow state; bounded epics/tasks; code review, QA and release gates; hooks only where a deterministic check protects a real boundary | Do not clone 49 agents or 75 workflows; do not hard-code Claude Code commands, permissions, model names, mandatory question patterns, browser-only prototype assumptions, or a fixed studio hierarchy |
| [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 15,402 stars; 82 Skills / 12 engines in README; commit `b673603e9cbb12c02bf8efe8f21881bbfeeae2e5` | Apache-2.0 | Router, Game Loop, prototype-fast, headless Godot testing, performance optimization, save systems, browser playtest, Steam publish, game docs, multiplayer | Detect the actual engine and version from project evidence; route by task plus engine; load only relevant specialist guidance; separate engine-neutral contracts from optional engine adapters; include real build/runtime checks | Do not import the entire 82-Skill library; do not force all engines into core; do not assume an engine-specific CLI or test runner is installed; GDD authoring stays with GDD-Forge |
| [Agentic Gamedev Skills](https://github.com/abagames/agentic-gamedev-skills) | 55 stars; commit `23cc9763a2538f66eb0af1b727dcf877b44f07c6` | MIT | gameplay invariants, turn-based verification, adversarial repair validation, implementation coverage, state divergence, blind restoration, expensive batch gating, agent dispatch, workflow refinement, headless Godot | Convert design promises into code invariants; reproduce and locate the first divergent event; test a patch against pre-patch failure, post-patch success and neighboring cases; audit behavior families; freeze methods before expensive batch work | Do not apply strict two-player turn-based contracts to real-time or multiplayer games; do not claim blind independence when no isolated reviewer exists; do not make every task a costly audit |
| [Setcode Gamedev Skills](https://github.com/setcodes/gamedev-skills) | 19 stars; 3 Skills; commit `096c224aa498a789fa99d476583029fcb9f538e1` | MIT | game-designer, godot-gamedev, blender-game-assets; per-Skill references and optional Codex metadata | Keep Skills small and installable independently; make tool prerequisites explicit; separate engine-neutral rules from engine-specific APIs; keep optional DCC/MCP integrations out of core | Do not duplicate GDD-Forge's game-designer responsibility; do not make Blender MCP or Godot mandatory |
| User-owned [complete-game-production](https://github.com/JulyArtistFeng/complete-game-production) | Private v2.0; commit `406700ac764e5fbab63f5c38ed520a7945a3bd1c` | No repository license declared; internal reference only | Existing project intake, player-journey milestones, evidence and input fingerprints, save migration, source/asset pipeline, production gate | Reuse lessons about actual player journeys, source-to-build traceability, save compatibility, evidence freshness, and honest scope/status reporting | Do not duplicate its broad game-design, narrative, content and asset-direction ownership; no files are copied; this repo remains unchanged |
| User-owned [GDD-Forge](https://github.com/JulyArtistFeng/gdd-forge) | Public v6.6.0; commit `1778a8360c988cf39af7b5ecae8ed81482db1971` | MIT | Current `SKILL.md`, `references/66-production-handoff.md`, `examples/handoff/handoff.json`, `scripts/handoff_check.py` | Consume `gdd-handoff/1`; preserve design authority, stable IDs, acceptance, recovery, dependencies and source evidence | Do not merge JulyArtist-GameDev-Forge into GDD-Forge; do not fork the handoff format or rewrite design docs |

## Cross-source synthesis

1. **Small router, not a studio simulation.** One root Skill routes to a small set of focused Skills. Optional specialists are loaded only for the current task.
2. **Project evidence before engine advice.** Detect engine/version and current build from the target repository; never infer from a previous project or a popular engine.
3. **Design-to-code invariants.** Turn approved design promises into observable assertions, state transitions and failure/recovery behavior.
4. **Reproduction before diagnosis.** Use a minimal repro, deterministic seed/input tape where available, and the first state divergence; do not guess at root cause.
5. **A patch must survive adversarial checks.** Verify the original defect, relevant healthy paths, lifecycle/persistence boundaries, and a counterexample that would expose an overfit fix.
6. **Measure performance on the intended target.** Use a repeatable route, release-like build, frame-time distribution and target-device headroom; never optimize from FPS anecdotes alone.
7. **Build identity is part of evidence.** Bind test and performance results to the exact source/build, command, environment, output and input hashes where practical.
8. **Agent orchestration is late.** First prove the Skills work with one coordinator. Add agents only when independent tasks and integration checks demonstrate a measurable benefit.

## Confidence and limitations

Repository README and metadata claims were treated as capability descriptions, not proof of delivered quality. The source review is selective, not exhaustive. No upstream code was executed or copied in this research pass. This ledger is a research record, not a benchmark of game quality.

## Official engine documentation consulted

| Documentation | Use in this project | Limitation |
|---|---|---|
| [Godot command line tutorial (latest)](https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html) and [stable](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) | Confirmed documented command patterns for headless mode, resource import, script execution and export. | These pages do not prove the installed editor supports a flag; confirm with that binary's `--help` and version-matched docs. No runtime was executed in this authoring environment. |
| [Unity Editor command line arguments](https://docs.unity3d.com/6000.0/Documentation/Manual/EditorCommandLineArguments.html) and [build from command line](https://docs.unity3d.com/6000.0/Documentation/Manual/build-command-line.html) | Reviewed batch-mode, test and build workflows for a possible future adapter. | No Unity adapter is included or runtime-verified. |
| [Unreal Engine 5.9 Automation Test Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine) and [Run Automation Tests](https://dev.epicgames.com/documentation/en-us/unreal-engine/run-automation-tests-in-unreal-engine) | Reviewed automation-test and command-line execution concepts for a possible future adapter. | No Unreal adapter is included or runtime-verified. |


## 2026-12-16 refresh and production-capability synthesis

| Source | Reviewed HEAD | Observed license | Selected method | Not copied |
|---|---|---|---|---|
| [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | `d929391f9a12682101db3dc0e1bb4284d3cc6fc5`; 15,624 stars snapshot | Apache-2.0 | Current task/engine router; Game Loop play/replay and bounded passes; asset families, manifests, normalization and provenance; audio buses/adaptive transitions/listening; Game Feel; UI/UX; Technical Art. | No wholesale import of 82 Skills, no copied prose/code/assets, no forced engine or tools. |
| [PStack](https://github.com/cursor/plugins/tree/main/pstack) | cursor/plugins `ddb8f8d2a0ba1b73f23431b5f03c80a3dfc6a108`; PStack LICENSE inspected | MIT | TDD when practical, architecture alternatives, adversarial read-only review, proof against real artifacts, verifiable units, context recovery. | No provider/model names, Cursor-only commands, fixed subagent topology or verbatim persona text. |
| [game-dev-skills](https://github.com/ThiagoFdaSLopes/game-dev-skills) | `0b57f930cee5fcb5fb4b3f90cf6e41b180e43445`; 3 stars snapshot | MIT | Small task routing, planning separate from implementation, project profile precedence, verified/inferred evidence, safety defaults. | No duplicate GDD role or untested host claims. |
| [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | `abc0de79d6ceb0b5d7aa693945849b3937afbe6a`; 43,393 stars snapshot | MIT | Specialist coordination and quality gates as later candidates. | No large agent roster in this release. |
| [Agentic Gamedev Skills](https://github.com/abagames/agentic-gamedev-skills) | `23cc9763a2538f66eb0af1b727dcf877b44f07c6`; 55 stars snapshot | MIT | Invariants, first-divergence debugging, adversarial repair checks, blind reconstruction and semantic mutation. | No independent-review claim without fresh context/isolation. |

### Original adaptations in 0.4.0-alpha
- Added nine focused Skills: game-loop, asset-production, audio-design, game-feel, technical-art, game-ui-ux, architecture-review, test-engineering and independent-review.
- Added a player-ready demo gate: small gameplay scope is allowed, but public/player-facing demos require reusable production-intent art and audio. Internal greybox is explicitly labelled.
- Added game-art-manifest/1 and game-audio-manifest/1 schemas, candidate examples and a standard-library validator. Approval requires hashes, resolved rights, disclosure completion and appropriate visual/playback/mix review. The validator cannot judge artistic merit or legal rights.
- Expanded routing coverage from 14 cases / 7 Skills to 32 cases / 16 child Skills. This is static coverage lint, not a model benchmark.
- Preserved GDD-Forge handoff, engine-neutral root, seven execution Skills and Godot adapter. No Agent roster or engine lock was added.

### PStack method mapping
| Method | Adaptation |
|---|---|
| TDD when practical | test-engineering failing-first guidance and brittle-test escape hatch |
| Architect before consequential code | architecture-review alternatives and state ownership |
| Interrogate/adversarial review | independent-review verified-findings-only rule |
| Prove it works | exact revision/build evidence and real artifact verification |
| Sequence verifiable units | bounded tasks and Game Loop pass log |
| Guard context | load only routed specialists |

### Research limitations
Targeted file/metadata review, not exhaustive evaluation of every upstream Skill. Star counts are discovery snapshots, not quality scores. Upstream repositories were inspected, not executed as dependencies. Local Skills are original adaptations; existence does not prove model behavior. Host routing and real-game production evaluation remain open.
