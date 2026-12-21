# JulyArtist-GameDev-Forge

**AI game-development execution and production Skills — not another GDD generator.**

A modular, engine-neutral Skill system for turning an approved design and verified project baseline into implemented, playable and evidenced game milestones. JulyArtist-GDD-Forge remains the design authority; GameDev-Forge owns implementation, production workflow and verification.

## Current package

- Product: `JulyArtist-GameDev-Forge`
- Current version: `0.7.0-alpha`
- Root Skill ID: `gamedev-forge` (stable routing identity)
- Design interface: JulyArtist-GDD-Forge `gdd-handoff/1`
- Status: alpha milestone release candidate; M4 paired takeover pilot and Tideway multi-step redo are integrated into `main`. See [M4 pilot closeout](docs/M4_PILOT_REPORT.md). The prior `v0.6.0-alpha` release is preserved.

## What 0.7.0-alpha consolidates

This release consolidates all merged work through M4, rather than introducing only the latest pilot.

- **Production super-agent core:** one accountable orchestrator, persistent project state, host-capability discovery, specialist routing and a conditional isolated-team operating model.
- **Production disciplines:** game loop, implementation, asset production, audio design, game feel, technical art, game UI/UX, architecture review, testing, debugging, performance, gameplay verification and build/release preparation.
- **Quality and evidence:** read-only project/worktree audit, task evidence ledger, visual target/runtime comparison, exploratory playtesting, creative quality review, cross-pack content integrity and source-byte provenance checks.
- **Art/audio-first pipeline:** visual/audio bibles, golden samples, presentation-first slice, player-ready demo gate, reusable pipelines and explicit human review requirements.
- **Runnable examples and adapters:** Lumenfall browser showcase, offline Chinese game studio, Tideway browser generator, optional Godot project generator and Godot adapter verification.
- **M4 coordination:** scoped work orders, review snapshots, serial/concurrent deterministic replay, paired Tideway takeover pilot, retained candidate submissions and multi-step redo.
- **Compatibility:** stable root Skill ID `gamedev-forge`; JulyArtist-GDD-Forge remains the design authority through `gdd-handoff/1`.

See [M4 pilot closeout](docs/M4_PILOT_REPORT.md), [roadmap](docs/ROADMAP.md), [coordination protocol](docs/COORDINATION.md), [Godot guide](docs/TIDEWAY_GODOT.md) and [validation report](docs/VALIDATION_REPORT.md).

This is an **alpha source release**. It does not certify arbitrary game production, commercial visual/audio quality, human playtesting, physical-device performance, intended-host routing accuracy or secure parallel execution on every host. Those gates remain explicit and evidence-bound..

## What 0.6.0-alpha added

能直接采用的概念稿，就按选定部分落地。将同一主体的造型、姿态、站位、环境和界面分别绑定到依据图，逐项记录采用与舍弃的细节。拆出可复用的题匾、图标和控件，保留实际文本与操作。每个状态都要核对实机，修正差异后复测。项目特例只在对应项目生效。

Follow the [concept and runtime comparison](docs/VISUAL_TARGETS.md#carry-a-design-through-every-appearance). The optional record shared with JulyArtist-GDD-Forge checks per-state findings, reference status and build digests. Use the [validation notes](docs/VISUAL_VALIDATION.md) for coverage and limits.

The 0.7.0-alpha consolidation includes all merged work through M4: scoped task handoffs and review snapshots, deterministic serial/concurrent build replay, a paired existing-project takeover pilot, multi-step undo/redo, generated browser and Godot Tideway projects, and the offline Chinese game studio. See [M4 pilot report](docs/M4_PILOT_REPORT.md), [coordination protocol](docs/COORDINATION.md), and [Godot Tideway guide](docs/TIDEWAY_GODOT.md).

This remains an alpha production toolchain, not a claim that arbitrary games can be shipped autonomously. Real-host agent isolation, broad independent benchmarks, human visual/audio approval, physical-device testing and production-project validation remain explicit open gates.

## What 0.5.0-alpha adds

- M3.1 merge: [CI 49874331963](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49874331963), 5/5 jobs PASS across Ubuntu/Windows × Python 3.12/3.13 plus desktop/mobile Chromium. Python suite: 151 tests per matrix job; browser smoke: 3 passed, 3 skipped.

- Game Loop for playable milestones, newcomer journeys and bounded iteration.
- Asset production, audio design, game feel, technical art and game UI/UX.
- Architecture review, test engineering and independent review.
- A player-ready demo gate: gameplay scope may be small, but player-facing demos require reusable production-intent art and audio.
- Engine-neutral game-art-manifest/1 and game-audio-manifest/1 schemas, candidate examples and a validator with path, provenance, rights, disclosure, review and hash checks.
- A production orchestrator for complete game lifecycles, persistent project state and capability-aware specialist routing.
- A host-capability router that discovers actual tools and installed specialist Skills, inspects exact schemas and validates a cost/privacy-aware capability snapshot.
- A project-state schema, safe dry-run/bootstrap utility and gate-dependency validator.
- A read-only project baseline audit reports Git state and worktree safety. Callers must enforce the verdict.
- The [verification ledger](docs/VERIFICATION_LEDGER.md) checks task artifacts and inputs against an expected commit and build digest.
- A signature-experience standard for the first 10 seconds, first interaction, first 3–5-minute loop and one memorable moment.
- Creative Quality Review for identity, originality, coherence, emotional impact, player agency, memorability and restraint, with an evidence-bound review record and a strict novelty-versus-scope decision.
- Content Integrity for normalized cross-pack entity/reference checks, declared dependency cycles, localization key parity and asset registry consistency.
- 46 static positive/negative routing cases across 22 child Skills, plus a human-adjudicated intended-host evaluation protocol and scorer. Static coverage is not a model-routing benchmark.
- A focused production system covering end-to-end orchestration, game-loop execution, art/audio production, game feel, technical art, UI/UX, architecture, testing and independent review.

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
| production-orchestrator | End-to-end production coordination, project state and specialist routing |
| host-capability-routing | Discover actual host tools, installed Skills and safe provider/toolchains |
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
| visual-review | Matched target/runtime visual inspection, drift triage and recheck |
| exploratory-playtesting | Structured route exploration, player friction and recovery testing |
| creative-quality-review | Creative coherence, originality, memorability and scope-aware critique |
| content-integrity | Cross-pack IDs, references, localization and asset validation |
| implementation | Bounded coding against approved design |
| gameplay-verification | Runtime journey and layered evidence |
| debugging | Reproduction, root-cause repair and adversarial regression |
| performance | Measured target-workload optimization |
| build-release | Reproducible builds and release preparation |

The root `SKILL.md` is the router; `production-orchestrator` is the always-on production coordinator for full-game and multi-discipline requests. `host-capability-routing` discovers the current host's real tools and prerequisite Skills rather than assuming a fixed provider roster. Individual Skills are under `skills/` and can be installed separately in an Agent Skills-compatible host. Each Skill includes optional `agents/openai.yaml` UI metadata for Codex; the instructions remain portable and do not require Codex-specific commands.

## End-to-end production evaluation

The [production benchmark protocol](docs/PRODUCTION_BENCHMARK_PROTOCOL.md) defines comparable runs for idea-to-slice, existing-project takeover and greybox-to-presentation upgrades. It records build health, design fidelity, runtime journey, visual/audio quality, first impression, performance, time, cost and evidence. No comparative superiority claim is made until real benchmark runs are adjudicated.

## Release safety

GitHub Actions quality workflows run checks only. They do not create tags, GitHub Releases, upload binaries or deploy demos. A release requires an explicit maintainer action following [Release Process](docs/RELEASE_PROCESS.md), including exact-commit verification and a license/rights review.

## Project baseline safety

Before editing an existing repository, run [Project Baseline Protocol](docs/PROJECT_BASELINE_PROTOCOL.md) and `scripts/audit_project_baseline.py`. The audit is read-only, records exact Git/worktree state and never authorizes in-place edits. Stop before mutation when the audit reports a dirty tree or an active Git operation. M4 is merged; see the [M4 pilot closeout](docs/M4_PILOT_REPORT.md) and its linked exact-commit CI evidence.

## Super-agent operating model

The default is one accountable orchestrator that maintains `.gamedev-forge/project.json`, discovers real host/tool capabilities, routes only relevant Skills and verifies each milestone. Multi-agent mode is enabled only when the host provides separate contexts and safe worktree/file isolation; otherwise the same roles run sequentially. See [Agent Operating Model](docs/AGENT_OPERATING_MODEL.md).

## Signature experience and creative impact

Use the [Signature Experience Standard](docs/SIGNATURE_EXPERIENCE_STANDARD.md) to build a memorable first 10 seconds, first meaningful interaction, first 3–5-minute loop and one signature moment. GameDev-Forge may improve presentation and feedback; changes to mechanics or creative canon return to JulyArtist-GDD-Forge.

## First runnable showcase: Lumenfall

[Open the offline review guide](docs/VISUAL_VALIDATION.md#lumenfall-runtime-review) to inspect desktop and touch routes, hear the captured audio and return build-specific findings. [Generate repair and inspection tasks](docs/VISUAL_VALIDATION.md#turn-findings-into-tasks) from returned reviews and recheck them on a later build.

The repository includes [LUMENFALL — The Last Tide](showcase/lumenfall/), a compact original browser game with a complete objective loop, three echo fragments, a sky-whale signature moment, a win/retry flow, desktop keyboard controls and mobile touch controls. Its Canvas art and Web Audio score are authored procedurally; the runtime loads no external assets.

See the [showcase README](showcase/lumenfall/README.md) for local play instructions, controls and production notes. A desktop/mobile Chromium Playwright suite is included; only the CI run tied to an exact commit can establish whether it passes. This is a small workflow demonstration, not a commercial-quality claim. Human art/audio approval, listening review, broader player feedback and target-device performance remain NOT ASSESSED. No live hosting or public deployment is claimed.

## Art and audio before content scale

Commercial-intent projects follow the [art-and-audio-first production pipeline](docs/ART_AUDIO_FIRST_PRODUCTION.md): establish visual/audio bibles, approve golden samples, build a small presentation-first playable slice, lock reusable production pipelines, and only then expand content. Record the decision with the [art/audio gate review template](docs/ART_AUDIO_GATE_REVIEW_TEMPLATE.md). Internal greybox work may test mechanics but cannot pass this gate.

## Player-facing demo quality

Read [Art-and-audio-first production pipeline](docs/ART_AUDIO_FIRST_PRODUCTION.md) and [Player-ready demo gate](docs/PLAYER_READY_DEMO_GATE.md). A demo shown to players must have coherent production-intent art and audio reusable in the full game, plus a complete small journey and honest evidence. Internal greybox is allowed only when labelled INTERNAL / GREYBOX.

See [media manifests](docs/MEDIA_MANIFESTS.md). Candidate examples are deliberately unapproved. The validator checks structure, hashes and declared review gates; it cannot judge artistic merit, sound quality or legal rights. Procedural source files may identify separate generated assets with distinct `asset_key` values.

See [repair, Godot pack checks, runtime captures and project checkpoints](docs/REPAIR_AND_BUILD.md) for reproducible commands, CI artifacts and coverage limits.

## Engine adapters

The core is engine-, language-, platform-, model- and vendor-neutral. Adapters are loaded only after project markers and the exact tool version are confirmed.

- `adapters/godot/` — first adapter; Godot 4.7.2 fixture runtime has been verified on Ubuntu and Windows CI.
- Unity and Unreal remain deferred pending real project demand and version-matched validation.

An adapter's presence does not make its engine mandatory. Fixture runtime does not prove the full game project, macOS, mobile devices, visual quality or audio quality.

## 中文离线游戏工坊

在仓库根目录运行下方命令，双击生成的 HTML 即可编辑、试玩和导出。也可以从成功的浏览器 CI 产物中打开 `test-results/studio/studio.html`。工作台不需要账号、服务器或 API 密钥。

```sh
python scripts/build_studio.py studio.html
```

| 玩法 | 可输入的指令示例 | 支持范围 |
| --- | --- | --- |
| 引潮人 | 改名为星港，4关，地图3 | 6 组固定地图，每组 1–8 关 |
| 微光之境 | 生命5，速度120，冲刺冷却1，脉冲冷却2秒 | 生命 1–5，速度 60–160%，冲刺 0.5–3 秒，脉冲 1–6 秒 |

在「引潮人」中点击「设计第一关」可自己摆放航灯，或随机生成一关。4×4 棋盘的起终点固定。自动修复会从全部 116 种唯一解布局中选择改动格数最少的一种。按「应用并试玩」后自定关卡替换第一关，切换地图仍保留。选择「恢复预设」移除自定关卡。新编辑器可打开旧项目，带自定关卡的项目需要新编辑器。

指令采用固定语法。任一参数无效时整条指令不生效。切换玩法会加载默认值，可撤销。保存项目会下载参数文件，重新打开后可继续编辑。导出游戏会生成可单独运行的 HTML。编辑器中的窄屏模式只改变视口宽度，不能代替实体设备测试。预览每次修改都会重新开始，请在关闭页面前保存需要保留的参数。

The offline studio is an optional browser adapter for these two rule sets. Use the main orchestrator for other approved designs. The browser job checks both exported games, including a four-stage puzzle and an action victory. Automated completion measures functionality only.

## Play a generated game

From the repository root, use Python 3.12+ to build **引潮人 / Tideway** in a new directory.

```sh
python scripts/build_tideway.py my-game
```

Open `my-game/index.html` in a browser. Drag, tap or use the arrow keys to visit every light once before reaching the boat. The generated file works offline with no package installation or API key. Save persistence depends on browser storage. The output also contains the brief and build digests.

To create a variation, copy `examples/tideway.json`, edit the title, seed and stages, and pass `--brief your-copy.json`. Choose 1–24 stages, grid size 4–6 and between 2n and n²−2 lights for grid width n. The compiler rejects unknown fields and stops if it cannot verify uniqueness within the search budget. The fixed mechanics apply only to this route puzzle. Other designs use the normal production workflow below.

CI exercises every sample stage on Chromium with keyboard and emulated touch, plus reload, undo, hints, drag and replay. Inspect `test-results/tideway/journey.json` and the captures in the browser diagnostics. The replay uses the generated solution. It checks execution, not player difficulty. For controlled comparisons, see [matched attempts](docs/PRODUCTION_BENCHMARK_PROTOCOL.md#compare-matched-attempts).

## Quick start

1. Open the target game repository and read its own instructions first.
2. Use `production-orchestrator` for a complete game or multi-discipline milestone; it will invoke `project-audit` before edits.
3. Bootstrap persistent project state with `python scripts/init_project.py --root <project> --project-id <id> --name "<name>"` (dry-run by default). Inspect the preview; add `--apply` only when writing the new state file is authorized.
4. Supply the approved JulyArtist-GDD-Forge `gdd-handoff/1` package or another explicitly approved specification.
5. Use `task-planning` to create the next small execution unit.
6. Load only the matching engine adapter after confirming project markers and exact tool version.
7. Implement one unit at a time; run the real player journey and record exact evidence.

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
python scripts/validate_project_state.py examples/project-state.json
python scripts/validate_host_capabilities.py examples/host-capabilities.json
npm install --no-save --package-lock=false @playwright/test@1.56.1
npx playwright install chromium
npm run test:browser
```

GitHub Actions checks Ubuntu/Windows and Python 3.12/3.13, plus a desktop/mobile Chromium smoke job for Lumenfall. These checks validate repository contracts and the sample's browser journey; they do not replace intended-host model routing, human art/audio review, accessibility evaluation or target-device performance tests.

## Technology policy

The core is engine-, language-, platform-, model- and vendor-neutral. Engine-specific guidance belongs in optional adapters under `adapters/`, with exact version detection and version-matched official references. Never auto-upgrade an engine or silently change a project's engine, language, platform, renderer, build system or dependencies.

## Rights and license

See [asset rights and provenance policy](docs/RIGHTS_AND_PROVENANCE.md), [roadmap](docs/ROADMAP.md), [definition of done](docs/DEFINITION_OF_DONE.md), [engine adapter contract](docs/ENGINE_ADAPTER_CONTRACT.md), [validation report](docs/VALIDATION_REPORT.md) and [visual validation](docs/VISUAL_VALIDATION.md).

The original materials in this repository are released under the **MIT License**. The license applies only to original JulyArtist-GameDev-Forge materials; linked or referenced third-party projects and materials retain their own licenses and terms. See [LICENSE](LICENSE) and [LICENSE_STATUS.md](LICENSE_STATUS.md).

## 多任务交接与复验

[任务隔离操作说明](docs/COORDINATION.md)提供了按文件分配任务、检查越界修改和重新核对评审副本的命令。浏览器测试会把串行与并行构建结果逐字节对照实际试玩过的版本。这里测量的是构建进程，独立 AI 评审仍需单独记录。

## 从同一份关卡生成 Godot 工程

运行 `python scripts/build_tideway_godot.py my-game`，在 Godot 4.8 中导入新目录下的 `project.godot`，按 F5 运行。鼠标单击或方向键移动，Backspace 撤回，H 提示，R 重置，M 静音，过关后按 Enter 继续。自定义数据可通过 `--brief` 传入，格式见 examples/tideway.json。浏览器和 Godot 使用相同的关卡路线，显示和操作各自实现。Godot 版暂不支持网页存档或 Studio 的项目文件。

[Godot 工程复验步骤](docs/TIDEWAY_GODOT.md)

### 《引潮人》多步重做

网页版支持连续撤回和重做。点击上一格、按 Backspace 或点「撤回」，再用 Y 或「重做」恢复。换关、重开、刷新或手动走出下一步会清空重做历史。旧存档格式保持不变。参见[六份匿名交付的对照实验](evals/tideway-pilot/README.md)。
