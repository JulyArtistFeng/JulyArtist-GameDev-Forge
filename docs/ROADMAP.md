# Roadmap and milestone gates

## M0 — Freeze product boundary

**Status: complete.**

- GDD-Forge v6.6.0 is the independent design-side baseline at `1778a8360c988cf39af7b5ecae8ed81482db1971`.
- GDD-Forge's existing `gdd-handoff/1` is the design-to-execution interface.
- The private `complete-game-production` v2.0 repository was inspected as a user-owned predecessor/reference and left unchanged.
- The owner created the public `JulyArtist-GameDev-Forge` repository. The package remains unlicensed until the owner chooses a license.

## M1 — Research and selective distillation

**Status: initial research complete; ongoing.**

- Compared workflow systems, engine skill libraries, verification/debugging skills and small modular Skill collections.
- Recorded inspected sources, commits, observed licenses, selected methods and rejection rationale.
- Methods only by default. Do not copy code, Skill text, prompts, agent personas, assets or complete workflows.
- Add a research candidate only when it closes a named capability gap; do not grow the dependency list for prestige or star count.

## M2 — Core Skills and execution contracts

**Status: first implementation included; exit gate remains open.**

- Seven child Skills plus one root router, with optional Codex UI metadata for all eight.
- `gamedev-dev-task/1` schema, sample, standard-library validator and path/evidence guards.
- Fourteen positive/negative routing scenarios cover all seven child Skills.
- Unit tests cover Skill routing, task validation and adapter metadata.
- A repeatable intended-host model-routing evaluation protocol is documented in `evals/MODEL_ROUTING_PROTOCOL.md`.
- Exit gate: run the model-based routing suite in the intended host, independent review, and at least one real-project execution sample. No GDD duplication.

## M3 — Engine adapters and automation

**Status: fixture runtime smoke verified on Godot 4.7.2 Ubuntu/Windows; full-project gate pending.**

- The core remains engine-neutral. Adapters are optional and loaded only after project markers and exact engine version are confirmed.
- A read-only cross-engine project marker probe is included for Godot, Unity and Unreal. It distinguishes Unity project-pinned versions from Godot compatibility hints and Unreal association IDs, and fails closed on ambiguous roots.
- First adapter: Godot. It documents import, headless startup, project-owned test harnesses, conditional C# build, export and evidence capture.
- A clean Godot 4.7.2 fixture and paths-filtered GitHub Actions workflow passed exact version identity, resource import, headless main-scene startup, project-owned SceneTree script execution and negative preflight on Ubuntu and Windows runners.
- This verifies only the adapter command fixture. The full private game project, macOS, C#/.NET, visual/audio, physical input, device, performance and export dimensions remain separate and not assessed.
- Next: validate the adapter against an authorized real-project checkout using its pinned editor and existing test runner. Record logs and exact binary version; do not copy private game source into this public tooling repository.
- Unity and Unreal adapters are deferred until actual project demand and version-matched command validation justify them.
- Later M3 work: save migration probes, build identity checks, platform/device test templates, performance capture and CI integration.

## M4 — Agent coordination and real-project validation

**Status: deliberately deferred.**

- Only after M2/M3 Skills prove useful, add a small coordinator and optional roles for implementation, independent review and test execution.
- No fixed 49-agent roster. No parallel edits to shared files without ownership and integration boundaries.
- Validate with independent tasks, exact handoffs, conflict checks, integration tests and a real player journey.
- Compare against a single-agent baseline on completion time, regressions, rework, test quality and user-visible outcome. Agent count is not a success metric.
- Use a real project only within the user's approved scope. A fixture validates tooling, not commercial game quality.

## Release gate

Do not call JulyArtist-GameDev-Forge complete or production-ready until the M2 and M3 gates pass, M4 coordination has evidence if an Agent is included, the owner has chosen a license, and real-project limitations are stated. Useful Skills can ship as an alpha before the Agent exists; do not simulate a large studio to make the package look complete.
