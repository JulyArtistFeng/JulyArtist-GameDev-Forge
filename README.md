# JulyArtist-GameDev-Forge

**AI game-development execution and production skills — not another GDD generator.**

A modular, engine-neutral Skill system for turning approved design and a verified project baseline into implemented, playable and evidenced game milestones. GDD-Forge remains the design authority; GameDev-Forge owns implementation, production workflow and verification.

## 0.4.0-alpha capabilities
- Game Loop: playable milestones, ordinary-control playtests, bounded iteration and clean handoff.
- Asset production, audio design, game feel, technical art and game UI/UX.
- Architecture review, test engineering and independent review.
- Player-ready demo gate: small gameplay scope is acceptable; disposable art and placeholder music are not acceptable in player-facing demos.
- game-art-manifest/1 and game-audio-manifest/1 schemas, candidate examples and validator.
- 32 static positive/negative routing cases across 16 child Skills.
- Seven original execution Skills, GDD handoff and engine-neutral policy retained.

Alpha only: no claim that a model has passed intended-host routing or that a complete commercial game has passed visual, audio, device or human playtesting.

## Product boundary
- **GDD-Forge** owns creative direction, mechanics, world, narrative, progression, scope, design QA and approved handoff.
- **JulyArtist-GameDev-Forge** owns project inspection, architecture review, implementation, art/audio production workflow, engine integration, automated/runtime verification, debugging, performance, builds and release preparation.
- Shared contract: GDD-Forge `gdd-handoff/1`. Preserve IDs, hashes, dependencies, acceptance and recovery. Do not rewrite design canon during implementation.

## Included Skills
| Skill | Responsibility |
|---|---|
| project-audit | Read-only project baseline, engine/version discovery |
| task-planning | Approved requirements to bounded tasks |
| game-loop | Playable milestones, newcomer journeys, iteration |
| asset-production | Coherent art, normalization, provenance, in-game review |
| audio-design | Music, SFX, ambience, buses, adaptive transitions, listening |
| game-feel | Timing, motion, camera and action feedback |
| technical-art | Shaders, lighting, particles and rendering budgets |
| game-ui-ux | HUD, menus, navigation, focus, responsive UI and accessibility |
| architecture-review | Read-only architecture, state ownership, blast radius |
| test-engineering | Behavior tests, invariants, regression and runner validation |
| independent-review | Fresh-context reconstruction and adversarial review |
| implementation | Bounded coding against approved design |
| gameplay-verification | Runtime journey and layered evidence |
| debugging | Reproduction, root-cause repair and adversarial regression |
| performance | Measured target-workload optimization |
| build-release | Reproducible builds and release preparation |

## Player-facing demo quality
Read [Player-ready demo gate](docs/PLAYER_READY_DEMO_GATE.md). A demo shown to players must have coherent production-intent art and audio reusable in the full game, plus a complete small journey and honest evidence. Internal greybox is allowed only when labelled INTERNAL / GREYBOX.

See [media manifests](docs/MEDIA_MANIFESTS.md). Candidate examples are deliberately unapproved. The validator checks structure, hashes and declared review gates; it cannot judge artistic merit, sound quality or legal rights.

## Engine adapters
Core is engine-, language-, platform-, model- and vendor-neutral. Adapters load only after project markers and exact tool version are confirmed. Godot is the first fixture-verified adapter. Unity and Unreal remain deferred pending real project demand and version-matched validation.

## Validation
```sh
python -m compileall -q scripts tests
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/audit_skills.py
python scripts/audit_scenarios.py
python scripts/audit_adapters.py
python scripts/validate_media_manifest.py examples/game-art-manifest.json
python scripts/validate_media_manifest.py examples/game-audio-manifest.json
python scripts/probe_project.py .
python scripts/validate_dev_task.py examples/dev-task.json
```
GitHub Actions checks Ubuntu/Windows and Python 3.12/3.13. Static coverage is not a model-routing benchmark. Fixture runtime is not full-game validation. See validation report, roadmap and definition of done.

## Research and rights
See [research ledger](docs/RESEARCH_LEDGER.md) and [rights policy](docs/RIGHTS_AND_PROVENANCE.md). Methods are adapted in original wording and structure; no upstream Skills, prompts, agents, art or audio are copied. Stars are discovery snapshots, not proof of quality.

## License
No distribution license has been selected. Public visibility does not grant reuse rights. See LICENSE_STATUS.md.
