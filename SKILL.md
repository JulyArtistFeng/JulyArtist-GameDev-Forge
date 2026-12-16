---
name: gamedev-forge
description: "Execute approved game designs in an existing or new game project: inspect the project, create and verify reference screens before visual implementation, plan bounded implementation tasks, code, test, debug, profile, build and prepare delivery. Use when the user asks to implement, fix, verify, optimize or package a game. Do not use as a replacement for GDD-Forge or to invent or silently change approved game design."
---

# JulyArtist-GameDev-Forge 0.3.0-alpha

JulyArtist-GameDev-Forge turns approved design and a real project baseline into verified implementation work. It is an execution skill system, not a game engine, a code generator that ignores project context, or a second GDD authoring system.

## Authority and boundary

1. Read repository instructions, current branch/status, project metadata, build entrypoints, tests, save format, asset pipeline, and relevant approved design before editing.
2. Treat the user's explicit constraints and approved design handoff as design authority. Existing code is evidence of what is implemented, not permission to redefine the design.
3. Accept the GDD-Forge `gdd-handoff/1` contract where present. Preserve its unit IDs, file paths, hashes, dependencies, acceptance, recovery, and target roots. Do not rewrite the source handoff.
4. If implementation reveals a design ambiguity or a better-but-different player experience, record a deviation and return the decision to the user/GDD-Forge. Do not silently change canon, scope, platform, engine, or balance intent.
5. Never assume an engine, language, platform, device, model, agent runtime, or tool. Detect the actual project and version from repository evidence. Keep the core technology-neutral.

## Engine adapter policy

1. Detect the engine from the actual project markers and corroborate it with project configuration and installed tool output.
2. Detect the exact editor/toolchain version. If the version is missing, conflicting or unsupported by the adapter, stop before version-sensitive edits and report the uncertainty.
3. Load only the matching adapter under `adapters/`. Adapters are optional references; they do not make an engine mandatory and must not override project-local instructions.
4. Treat adapter commands as candidate procedures, not proof. Confirm flags against the installed binary and version-matched official documentation before execution.
5. Record engine version, executable identity, command, exit code, logs and output hashes. If the engine is unavailable, mark engine validation BLOCKED/NOT ASSESSED; do not simulate a pass.

## Route by task

- New takeover, unknown repository, unclear baseline: read `skills/project-audit/SKILL.md`.
- Convert approved requirements into executable work: read `skills/task-planning/SKILL.md`.
- Implement a bounded task: read `skills/implementation/SKILL.md`.
- Verify behavior or a milestone: read `skills/gameplay-verification/SKILL.md`.
- Reproducible defect or failed regression: read `skills/debugging/SKILL.md`.
- Frame time, memory, load time, thermal or performance budget: read `skills/performance/SKILL.md`.
- Export, package, installer, build pipeline or release candidate: read `skills/build-release/SKILL.md`.

Load only the relevant Skill, the matching engine adapter when needed, and directly needed references. Do not read the whole library for a small task.

## Default execution loop

**Before coding features or a visual overhaul**, inspect the whole design and amendments, then follow [visual targets](docs/VISUAL_TARGETS.md). Reuse selected views if current. Generate and inspect missing full-screen images yourself for the actual route, including exploration, operation screens, the main encounter and outcome as applicable. Account for end-state occupancy, expansion, projected actor positions and sizes, icon ink, type and hit bounds. Check the target against the design and the user's priorities, correct mismatches and carry it into task acceptance. Do not require routine user approval. Respect text-only and technical-only requests. Compare the same states in the actual build and repair drift before delivery.

1. **Baseline:** identify the exact repository, commit, engine/version, target platform, working-tree changes, and relevant design units. Preserve uncommitted user work.
2. **Scope:** define one observable player-facing or engineering outcome, in-scope files/systems, exclusions, dependencies, risk, and rollback point.
3. **Plan:** write the smallest task whose completion can be independently verified. Reuse the project's issue/task format rather than creating duplicate planning systems.
4. **Implement:** inspect the existing implementation, change the root cause, preserve local conventions, and avoid unrelated refactors.
5. **Verify:** run the tests and runtime journey that distinguish correct behavior from plausible wrong implementations. Add regression coverage for repaired defects.
6. **Report:** identify the exact diff/build, commands actually run, evidence, PASS/FAIL/BLOCKED/NOT ASSESSED status, design deviations, and remaining work.

## Evidence rules

- A file existing, a menu appearing, a test being present, or a command being listed is not proof that the behavior works.
- Do not mark a check PASS unless it actually ran against the identified revision/build and its result was inspected.
- Distinguish static checks, unit tests, integration tests, headless smoke, actual runtime play, visual/audio review, target-device tests, and human playtests.
- Missing tools or hardware produce an explicit NOT ASSESSED/BLOCKED result, not a guessed pass.
- A fix must pass the original reproduction and relevant neighboring healthy cases. High-risk fixes also receive adversarial validation.
- A build is not a release. Publishing, store submission, account changes, destructive migrations, or external deployment require explicit authorization.

## Completion

A task is complete only when its acceptance criteria are met, relevant evidence is attached to the exact revision, no unresolved blocking deviation is hidden, and the report distinguishes what was implemented from what was verified. A milestone is not complete merely because its documents or task list are complete.

## Agent policy

This release is Skills-first. Do not spawn a permanent multi-agent studio, create a large fixed agent roster, or assume the host supports subagents. Agent orchestration is a later milestone and must be justified by successful Skill-level workflows and measured integration benefit.
