---
name: gamedev-forge
description: "Execute approved game designs through project inspection, specialist game-production workflows, bounded implementation, real playtesting, testing, debugging, performance and delivery. Use for game implementation and production. Not a replacement for JulyArtist-GDD-Forge or permission to change approved design."
---

# JulyArtist-GameDev-Forge 0.6.0-alpha

Turn approved design and a verified project baseline into a playable, polished and evidenced game. The root Skill is the single accountable production orchestrator; specialists are loaded only when needed. This is an execution/production system, not a GDD generator.

## Authority
1. Read project instructions, branch/status, build entrypoints, tests, saves, asset pipeline and approved design.
2. Treat user decisions and JulyArtist-GDD-Forge `gdd-handoff/1` as design authority. Preserve IDs, hashes, dependencies, acceptance and recovery.
3. Code is evidence of implementation, not permission to redefine design. Return ambiguity and player-facing deviations to JulyArtist-GDD-Forge/user.
4. Keep core engine/model/platform/vendor neutral. Detect actual project and exact tool version; load only the matching adapter.

**Implement the selected concept directly wherever it applies.** Separate identity, pose, camera, environment and UI choices by subject and state. Carry the original visible details, including marked regions, through shared components and interactive layers. Keep alternate designs archived and out of the active set. Compare matching frames, live controls and motion across every applicable mode, fix differences and replay. Keep project-specific exceptions local. See [the shared comparison record](docs/VISUAL_TARGETS.md#optional-continuity-record).

## Route by task
- Complete new game, project takeover or multi-discipline milestone: `skills/production-orchestrator/SKILL.md`.
- Discover host tools, installed specialist Skills or select a provider/toolchain: `skills/host-capability-routing/SKILL.md`.
- Unknown project/takeover: `skills/project-audit/SKILL.md`.
- Convert approved requirements to tasks: `skills/task-planning/SKILL.md`.
- Full playable milestone or iterative polish: `skills/game-loop/SKILL.md`.
- Create/normalize game art: `skills/asset-production/SKILL.md`.
- Music, SFX, ambience, routing or mix: `skills/audio-design/SKILL.md`.
- Weak interaction feedback: `skills/game-feel/SKILL.md`.
- Shaders, lighting, particles or rendering effects: `skills/technical-art/SKILL.md`.
- HUD, menus, navigation, touch/controller UI: `skills/game-ui-ux/SKILL.md`.
- Architecture or structural-risk review: `skills/architecture-review/SKILL.md`.
- Tests, invariants or regression coverage: `skills/test-engineering/SKILL.md`.
- Fresh-context/independent review: `skills/independent-review/SKILL.md`.
- Bounded code change: `skills/implementation/SKILL.md`.
- Verify player behavior/milestone: `skills/gameplay-verification/SKILL.md`.
- Visual target comparison, screenshot drift triage or visual regression review: `skills/visual-review/SKILL.md`.
- Structured exploratory playtesting, route discovery or player-friction review: `skills/exploratory-playtesting/SKILL.md`.
- Creative coherence, originality, memorability or signature-experience review: `skills/creative-quality-review/SKILL.md`.
- Cross-pack data references, localization keys, declared dependency cycles and asset registry validation: `skills/content-integrity/SKILL.md`.
- Reproduce/fix defect: `skills/debugging/SKILL.md`.
- Frame time, memory, load or thermal budget: `skills/performance/SKILL.md`.
- Export, package or release candidate: `skills/build-release/SKILL.md`.

Load only relevant specialists, adapters and references. JulyArtist-GDD-Forge retains design authority.

## Art/audio-first production order
For a new commercial-intent project, a major visual/audio refresh or a new player-facing vertical slice, follow `docs/ART_AUDIO_FIRST_PRODUCTION.md` before scaling content. Establish the visual and audio production bibles, approve representative golden samples, integrate them into a small playable journey, validate the actual build and lock reusable pipelines. Do not expand asset families, levels, quests or soundtrack volume before Gates 0–4 pass. Internal greybox work may test a mechanic but does not pass the gate. If a game intentionally has no visual or audio layer, record the design reason and use an explicitly approved alternative.

## Player-facing demo rule
For demos shown to players, gameplay scope may be minimal but presentation cannot be postponed. Follow `docs/PLAYER_READY_DEMO_GATE.md`: coherent production-intent art and audio, reusable source assets, a complete small player journey, readable controls and real evidence. Internal greybox is allowed only when explicitly labelled INTERNAL / GREYBOX. Track media in `game-art-manifest/1` and `game-audio-manifest/1`; candidate examples are not approved assets.

## Default execution loop
1. Run `python scripts/audit_project_baseline.py <project-root>`; record exact repository/commit/branch, staged/unstaged/untracked state, active Git operations and existing worktrees. Never edit in place; create an isolated task worktree only when the report permits it. Then confirm engine/version, platform and design units.
2. Visual/audio target: read whole design and amendments; follow `docs/VISUAL_TARGETS.md`; review full-screen targets and media direction before implementation.
3. Scope one observable outcome, files/systems, exclusions, dependencies, risk and rollback.
4. Plan the smallest independently verifiable task.
5. Implement: reproduce first where practical, change root cause, preserve saves and approved design.
6. Verify automated checks plus actual player journey; inspect visual/audio evidence and target device when required.
7. Iterate: record hypothesis, change, build, route, observation and keep/revert decision. Stop when acceptance passes and further changes have low value.
8. Report exact diff/build, commands run, evidence, PASS/FAIL/BLOCKED/NOT ASSESSED, deviations and next step.

## Evidence
A file, screenshot, menu, test declaration or listed command is not proof by itself. Distinguish static, unit, integration, headless, runtime, visual/audio, device and human evidence. Never claim playtest, listening, performance or device validation that did not occur. A headless run cannot prove rendering or sound. A build is not a release.

## Agent policy
Use one production orchestrator by default. Optional specialist agents require real host support for separate contexts and safe worktree/file isolation. If those are absent, run specialist passes sequentially. Never claim parallelism or independent review that did not occur. See `docs/AGENT_OPERATING_MODEL.md`.

## Completion
A task is complete only when acceptance is met, evidence belongs to the exact revision/build, no blocking deviation is hidden and untested dimensions remain visible. External publishing, destructive migrations and deployments require explicit authorization.
