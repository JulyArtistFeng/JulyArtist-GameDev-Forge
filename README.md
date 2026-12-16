# JulyArtist-GameDev-Forge

**AI game-development execution skills — not another GDD generator.**

JulyArtist-GameDev-Forge is a modular, engine-neutral skill system for turning an approved game design and a verified project baseline into bounded implementation tasks, working code, meaningful tests, reproducible builds, and honest delivery evidence.

## Visual targets before implementation

先通读设计，生成并检视真实的画面参考图。识别正式容量、角色位置、图标和文字尺度。开发后用相同视口与玩家操作复查，返工后再次运行。两套工具共用 [画面交接与复查格式](docs/VISUAL_TARGETS.md)。

Use the [visual targets guide](docs/VISUAL_TARGETS.md) after whole-design review and before game feature work. Carry the selected frames, layout tolerances and data limits into the first task. Recheck in the running build. See the [validation limits](docs/VISUAL_VALIDATION.md).

## Product boundary

- **JulyArtist-GDD-Forge** owns game design: creative intent, mechanics, world, narrative, GDD, design QA, scope, and the approved design handoff.
- **JulyArtist-GameDev-Forge** owns implementation execution: project inspection, engineering task planning, coding, automated and runtime verification, debugging, performance, build, and release preparation.
- The interface is GDD-Forge's existing `gdd-handoff/1` contract. JulyArtist-GameDev-Forge consumes it; it does not silently rewrite it.
- Design conflicts are reported to the design owner or user. They are not resolved by changing approved design during implementation.
- The root Skill identifier remains `gamedev-forge` for stable routing. Contract identifiers such as `gamedev-dev-task/1` are also stable machine interfaces; they are not the product's display name.

## Current package status

- Product: `JulyArtist-GameDev-Forge`
- Version: `0.3.0-alpha`
- M0: independent product boundary established; repository created by the owner.
- M1: initial competitor research and method-only distillation recorded.
- M2: seven engine-neutral execution Skills, task contract, route-coverage checks, and a model-routing evaluation protocol are included. Intended-host model evaluation and real-project evidence remain open.
- M3: a read-only Godot/Unity/Unreal project-marker probe and pinned Godot 4.7.2 fixture workflow are included. Fixture smoke passes on Ubuntu and Windows; full-project, macOS, visual/audio and device validation remain unverified. Unity and Unreal adapters remain future work.
- M4: multi-agent orchestration remains deliberately deferred until the Skills and adapters prove useful in real execution.

This is an alpha package, not a claim that every workflow has been validated on a complete commercial game. Read `docs/ROADMAP.md`, `docs/DEFINITION_OF_DONE.md`, `docs/ENGINE_ADAPTER_CONTRACT.md`, and `docs/VALIDATION_REPORT.md`.

## Included Skills

| Skill | Responsibility |
|---|---|
| `project-audit` | Read-only project baseline, engine/version discovery, implementation inventory, and blockers. |
| `task-planning` | Convert approved requirements into bounded, dependency-aware implementation tasks. |
| `implementation` | Implement one scoped task while preserving the existing architecture and approved design. |
| `gameplay-verification` | Test requirements through appropriate static, automated, runtime, visual, device, and human evidence. |
| `debugging` | Reproduce, localize, repair root causes, and adversarially validate fixes. |
| `performance` | Measure target-device performance and compare optimizations under repeatable conditions. |
| `build-release` | Produce, identify, test, and prepare reproducible builds without publishing without authorization. |

## Optional engine adapters

The core Skills do not assume an engine. Adapter instructions are loaded only after the project has been identified from repository evidence and its engine/version are confirmed.

- `adapters/godot/` — first adapter, prioritized because a Godot project is part of the current development workflow. It provides version-aware import, headless smoke, test-runner integration, export and evidence guidance.
- Unity and Unreal are not bundled as partially tested placeholders. They will be added when a real project or validated fixture justifies them.

An adapter's presence does not mean its engine is mandatory. A documented command is not evidence that it ran successfully. The adapter audit explicitly records runtime verification status.

## Quick start

1. Open the target game repository and read its own instructions first.
2. Use `project-audit` to identify the real baseline. Do not infer an engine from the user's preferred engine or from another project.
3. Supply the approved GDD-Forge `gdd-handoff/1` package, or another explicitly approved specification.
4. Use `task-planning` to create the next small execution unit.
5. If an engine-specific workflow is required, load only the matching adapter after confirming the engine and exact version.
6. Implement and verify one unit at a time. Record actual evidence and unresolved gaps.

The root `SKILL.md` is the router. Individual Skills are under `skills/` and can be installed separately in an Agent Skills-compatible host. Each Skill also includes optional `agents/openai.yaml` UI metadata for Codex; the instructions remain portable and do not require Codex-specific commands.

## Local validation

Run the standard-library checks from the repository root:

```sh
python -m unittest discover -s tests -p "test_*.py"
python scripts/audit_skills.py
python scripts/audit_scenarios.py
python scripts/audit_adapters.py
python scripts/probe_project.py <project-root>
python scripts/validate_dev_task.py examples/dev-task.json
```

GitHub Actions runs the same checks on Linux and Windows with Python 3.12 and 3.13. These checks validate repository structure, contracts and declared coverage; they do not replace model-based routing evaluation or engine runtime tests.

## Technology policy

The read-only project probe identifies known project markers and conservatively distinguishes exact pins from compatibility hints or association IDs. The core is engine-, language-, platform-, model-, and vendor-neutral. Engine-specific guidance belongs in optional adapters under `adapters/`, with exact version detection and version-matched official references. Never auto-upgrade an engine or silently change a project's engine, language, platform, renderer, build system or dependencies.

## Research and rights

The research ledger records inspected repositories, commits, observed licenses, selected methods and rejection rationale. No third-party source code, Skill text, agent persona, prompt collection, art, audio, fonts, models or weights are included. See `docs/RESEARCH_LEDGER.md` and `docs/RIGHTS_AND_PROVENANCE.md`.

## License

JulyArtist-GameDev-Forge is released under the **MIT License**. Copyright (c) 2026 JulyArtistFeng. You may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the original project materials, subject to the conditions in the [LICENSE](LICENSE) file.

The MIT grant applies to the original materials in this repository. It does not relicense third-party projects or materials merely linked or referenced here; their respective licenses and terms continue to apply. Project names and third-party trademarks are not granted by this license.
