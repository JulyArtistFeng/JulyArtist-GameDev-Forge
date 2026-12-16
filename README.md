# JulyArtist-GameDev-Forge

**AI game-development execution and production Skills — not another GDD generator.**

A modular, engine-neutral Skill system for turning an approved design and verified project baseline into implemented, playable and evidenced game milestones. JulyArtist-GDD-Forge remains the design authority; GameDev-Forge owns implementation, production workflow and verification.

## Current package

- Product: `JulyArtist-GameDev-Forge`
- Candidate version: `0.4.0-alpha`
- Root Skill ID: `gamedev-forge` (stable routing identity)
- Design interface: JulyArtist-GDD-Forge `gdd-handoff/1`
- Status: alpha; the upgrade, media-validator hardening and routing-evaluation tooling commits passed the 4-job CI matrix. PR remains open; merge and release are separate steps.

## What 0.4.0-alpha adds

- Game Loop for playable milestones, newcomer journeys and bounded iteration.
- Asset production, audio design, game feel, technical art and game UI/UX.
- Architecture review, test engineering and independent review.
- A player-ready demo gate: gameplay scope may be small, but player-facing demos require reusable production-intent art and audio.
- Engine-neutral game-art-manifest/1 and game-audio-manifest/1 schemas, candidate examples and a validator with path, provenance, rights, disclosure, review and hash checks.
- 32 static positive/negative routing cases across 16 child Skills, plus a human-adjudicated intended-host evaluation protocol and scorer.
- A focused specialist system covering game-loop orchestration, art/audio production, game feel, technical art, UI/UX, architecture, testing and independent review.

This is an alpha capability release. Static routing coverage is not a model-routing benchmark. CI success does not prove a commercial game has passed visual, audio, device or human playtesting.

## Product boundary

- **JulyArtist-GDD-Forge** owns creative direction, mechanics, world, narrative, progression, scope, design QA and approved handoff.
- **JulyArtist-GameDev-Forge** owns project inspection, architecture review, implementation, art/audio production workflow, engine integration, automated/runtime verification, debugging, performance, builds and release preparation.
- The shared contract is [JulyArtist-GDD-Forge `gdd-handoff/1`](docs/DESIGN_HANDOFF.md). Preserve IDs, hashes, dependencies, acceptance and recovery. Do not rewrite design canon during implementation.

## Visual targets before implementation

先通读设计，生成并检视真实的画面参考图。识别正式容量、角色位置、图标和文字尺度。开发后用相同视口与玩家操作复查，返工后再次运行。两套工具共用 [画面交接与复查格式](docs/VISUAL_TARGETS.md)。

Use the [visual targets guide](docs/VISUAL_TARGETS.md) after whole-design review and before game feature work. Carry selected frames, layout tolerances and data limits into the first task. Recheck them in the running build. See [visual validation limits](docs/VISUAL_VALIDATION.md).

## Included Skills

| Skill | Responsibility |
|---|---|
| project-audit | Read-only project baseline, engine/version discovery |
| task-planning | Approved requirements to bounded, dependency-aware tasks |
| game-loop | Playable milestones, newcomer journeys and iteration |
| asset-production | Coherent art, normalization, provenance and in-game review |
| audio-design | Music, SFX, ambience, buses, adaptive transitions and listening |
| game-feel | Timing, motion, camera and action feedback |
| technical-art | Shaders, lighting, particles and rendering budgets |
| game-ui-ux | HUD, menus, navigation, focus, responsive UI and accessibility |
| architecture-review | Read-only architecture, state ownership and blast radius |
| test-engineering | Behavior tests, invariants, regression and runner validation |
| independent-review | Fresh-context reconstruction and adversarial review |
| implementation | Bounded coding against approved design |
| gameplay-verification | Runtime journey and layered evidence |
| debugging | Reproduction, root-cause repair and adversarial regression |
| performance | Measured target-workload optimization |
| build-release | Reproducible builds and release preparation |

The root `SKILL.md` is the router. Individual Skills are under `skills/` and can be installed separately in an Agent Skills-compatible host. Each Skill includes optional `agents/openai.yaml` UI metadata for Codex; the instructions remain portable and do not require Codex-specific commands.

## Art and audio before content scale

Commercial-intent projects follow the [art-and-audio-first production pipeline](docs/ART_AUDIO_FIRST_PRODUCTION.md): establish visual/audio bibles, approve golden samples, build a small presentation-first playable slice, lock reusable production pipelines, and only then expand content. Record the decision with the [art/audio gate review template](docs/ART_AUDIO_GATE_REVIEW_TEMPLATE.md). Internal greybox work may test mechanics but cannot pass this gate.

## Player-facing demo quality

Read [Art-and-audio-first production pipeline](docs/ART_AUDIO_FIRST_PRODUCTION.md) and [Player-ready demo gate](docs/PLAYER_READY_DEMO_GATE.md). A demo shown to players must have coherent production-intent art and audio reusable in the full game, plus a complete small journey and honest evidence. Internal greybox is allowed only when labelled INTERNAL / GREYBOX.

See [media manifests](docs/MEDIA_MANIFESTS.md). Candidate examples are deliberately unapproved. The validator checks structure, hashes and declared review gates; it cannot judge artistic merit, sound quality or legal rights. Procedural source files may identify separate generated assets with distinct `asset_key` values.

## Engine adapters

The core is engine-, language-, platform-, model- and vendor-neutral. Adapters are loaded only after project markers and the exact tool version are confirmed.

- `adapters/godot/` — first adapter; Godot 4.7.2 fixture runtime has been verified on Ubuntu and Windows CI.
- Unity and Unreal remain deferred pending real project demand and version-matched validation.

An adapter's presence does not make its engine mandatory. Fixture runtime does not prove the full game project, macOS, mobile devices, visual quality or audio quality.

## Quick start

1. Open the target game repository and read its own instructions first.
2. Use `project-audit` to identify the actual baseline, tools, entrypoints, save format and tests.
3. Supply the approved JulyArtist-GDD-Forge `gdd-handoff/1` package or another explicitly approved specification.
4. Use `task-planning` to create the next small execution unit.
5. Load only the matching engine adapter after confirming project markers and exact tool version.
6. Implement one unit at a time; run the real player journey and record exact evidence.

## Local validation

Run from the repository root:

```sh
python -m compileall -q scripts tests
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/audit_skills.py
python scripts/audit_scenarios.py
python scripts/audit_adapters.py
python scripts/validate_media_manifest.py examples/game-art-manifest.json
python scripts/validate_media_manifest.py examples/game-audio-manifest.json
python scripts/probe_project.py <project-root>
python scripts/validate_dev_task.py examples/dev-task.json
```

GitHub Actions checks Ubuntu/Windows and Python 3.12/3.13. These checks validate repository structure, contracts and declared coverage; they do not replace intended-host model routing or real-game runtime tests.

## Technology policy

The core is engine-, language-, platform-, model- and vendor-neutral. Engine-specific guidance belongs in optional adapters under `adapters/`, with exact version detection and version-matched official references. Never auto-upgrade an engine or silently change a project's engine, language, platform, renderer, build system or dependencies.

## Rights and license

See [asset rights and provenance policy](docs/RIGHTS_AND_PROVENANCE.md), [roadmap](docs/ROADMAP.md), [definition of done](docs/DEFINITION_OF_DONE.md), [engine adapter contract](docs/ENGINE_ADAPTER_CONTRACT.md), [validation report](docs/VALIDATION_REPORT.md) and [visual validation](docs/VISUAL_VALIDATION.md).

The original materials in this repository are released under the **MIT License**. The license applies only to original JulyArtist-GameDev-Forge materials; linked or referenced third-party projects and materials retain their own licenses and terms. See [LICENSE](LICENSE) and [LICENSE_STATUS.md](LICENSE_STATUS.md).
