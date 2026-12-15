# JulyArtist-GameDev-Forge 0.2.0-alpha validation report

**Validation date:** 2026-12-15  
**Package:** `JulyArtist-GameDev-Forge-0.2.0-alpha.zip`

## Structural checks

| Check | Result | Scope |
|---|---|---|
| Skill metadata and routing audit | PASS | Root router plus seven child Skills; unique names, valid frontmatter, valid local routes, non-trigger declarations, engine-neutral root and eight Codex UI metadata files |
| `gamedev-dev-task/1` example validator | PASS | Required fields, task/acceptance IDs, explicit engine decision, evidence references and safe relative paths |
| JSON artifact parsing | PASS | All repository JSON files parse |
| Routing coverage lint | PASS | 14 positive/negative scenarios cover all seven child Skills; not a model-based routing benchmark |
| Engine adapter audit | PASS | Manifest/evidence declaration audit; pinned Godot 4.7.2 fixture runtime was separately executed on Ubuntu and Windows |
| Unit tests | PASS | 32 tests passed on Python 3.13.5 (Linux) |

## Explicit limitations

- The Godot 4.7.2 adapter command fixture passed on Ubuntu and Windows CI runners (version check, import, main-scene startup, SceneTree script and negative preflight). The full private game project, macOS, visual/audio, physical input, export and target-device validation remain NOT ASSESSED.
- Unity and Unreal adapters are not included.
- No real game repository was modified or built as part of this package validation.
- No rendered runtime journey, visual/audio review, target-device test or performance profile was performed.
- No Agent or multi-agent orchestration is included.
- Model-based routing has a documented protocol but has not yet been executed in the intended host.
- The package has no distribution license.

## Local run details

- `python -m compileall -q scripts tests`: PASS
- `python -m unittest discover -s tests -p "test_*.py" -v`: PASS (32 tests)
- `python scripts/audit_skills.py`: PASS (8 Skills including root; 7 child routes)
- `python scripts/audit_scenarios.py`: PASS (14 cases; positive and negative for all 7 child Skills)
- `python scripts/audit_adapters.py`: PASS (1 adapter; Godot 4.7.2 fixture runtime verified on Ubuntu/Windows, bound to commit `e8d4b6128680e8e245f2f719c39155d3c45d79ff`; full-project runtime remains false)
- `python scripts/probe_project.py .`: PASS (expected UNKNOWN because this is a tooling repository, not an engine project)
- Godot marker fixture: PASS (detected `project.godot`; treated `config/features` value `4.7` as a compatibility hint, not the exact installed editor version)
- `python scripts/validate_dev_task.py examples/dev-task.json`: PASS (structure and references only)
- JSON parsing: PASS (4 JSON files)

GitHub Actions run [#15](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49550318846): PASS on all four matrix combinations (Ubuntu/Windows × Python 3.12/3.13), including 32 unit tests, Skill/routing/adapter audits, the read-only project probe, example validation and JSON parsing. The dedicated Godot 4.7.2 fixture workflow [#4](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49549347054) also passed on Ubuntu and Windows runners. Static package checks validate structure and contracts, not game quality or production readiness.
