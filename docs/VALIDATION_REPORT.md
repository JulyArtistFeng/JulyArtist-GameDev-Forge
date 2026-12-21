# JulyArtist-GameDev-Forge validation report

**Status:** the 0.5.0-alpha orchestrator branch head passed its recorded repository CI matrix and browser smoke. PR #1 was separately revalidated and merged into main. The new integration merge commit must be checked by its own CI run; prior green runs do not automatically validate it.

## Verified commit and run

- Commit: `5bf91fcd8a76b5d1a6deadf325d76f605f19c296`
- Branch: `upgrade/v0.4.0-game-production-skills`
- GitHub Actions run: [49773624366](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49773624366)
- Matrix: Ubuntu and Windows × Python 3.12 and 3.13.
- Result: **4/4 quality jobs PASS**.
- All jobs completed compile, unit tests, Skill audit, routing coverage audit, engine adapter audit, read-only project marker probe, dev-task validation, art/audio manifest example validation and JSON parsing.
- At the time of this historical run, the release-publish job was skipped because this was a pull-request branch. The current policy is stricter: quality CI is verification-only and contains no release-publish job.

## Media-manifest hardening commit

- Commit: `6ef0ef1b85fcc01bbcce5b07680630def07d994a`
- GitHub Actions run: [49777140173](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49777140173)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13.
- Added normalized relative-path checks, Windows-drive rejection, symlink containment, `asset_key` handling for multiple logical outputs from one source, stricter nested metadata schemas, and mandatory disclosure for approved AI-generated media.
- Expanded validator tests to cover those cases. This run validates the hardening commit; any later code commit still needs its own checks.

## Intended-host routing evaluation tooling

- Commit: `4f906fb23c32941ccc0106edd1f333e24f77841a`
- GitHub Actions run: [49781778767](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49781778767)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13; the suite ran 75 unit tests per job.
- Added a fresh-session host evaluation protocol, result CSV template and scorer for positive recall, negative specificity, route accuracy, boundary violations, unsupported claims and evidence coverage.
- The scorer distinguishes `VALIDATED_DATA_ONLY` from a thresholded `PASS`. No intended-host model evaluation was run as part of this commit.

## Intended checks

- Python compile and full unit suite.
- Skill audit: 17 total Skills (root + 16 children), each with Codex metadata.
- Routing lint: 32 cases across 16 child Skills; static coverage only.
- Engine adapter audit and existing Godot fixture workflow.
- Both media manifest examples validate as candidate assets.
- JSON parse across repository.
- Windows/Linux × Python 3.12/3.13 matrix.

## Scope and limits

The media validator checks structure, normalized relative paths, source-file containment, hashes and approval-state prerequisites. It does not authenticate sources, judge visual/audio quality or determine legal rights. Candidate examples are deliberately unapproved and reference no included production media.

An intended-host routing evaluation protocol, CSV template and scorer are now included under `evals/`; no actual host/model benchmark has been run or passed. The scorer distinguishes data validation from a thresholded PASS.

No separate independent reviewer run, full private game-project run, human playtest, listening review, target-device test or commercial game build is claimed by this report. Those remain open.

## Prior evidence

0.3.0-alpha and Godot 4.7.2 fixture results remain historical evidence for their exact commits. They do not validate later changes to this branch.


## Art/audio-first production pipeline

- Commit: `1f40f5d5b2b6194d510d385e20628670d3c449e4`
- GitHub Actions run: [49799247924](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49799247924)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13; the suite ran 79 unit tests per job.
- Added `docs/ART_AUDIO_FIRST_PRODUCTION.md` with six ordered gates: production brief, visual/audio bibles, golden samples, presentation-first playable slice, reusable pipeline lock and controlled content expansion.
- Expanded `asset-production`, `audio-design` and `game-loop` so large asset/cue/content batches cannot bypass the art/audio gates.
- Added a copyable art/audio gate review template with build identity, visual/audio scorecards, target-device listening matrix, evidence traceability and human sign-off.
- Added regression tests for gate ordering, golden samples, real listening, human review and content-scale blocking.

This CI run validates repository contracts and tests only. It does **not** claim that a real game's art or music has been created, reviewed, listened to, approved or tested on target hardware. Real-project visual/audio validation remains pending.


## Production bible templates and gate-review template

- Commit: `517648671a0bd7fa7adc2991a65cc289be70605e`
- GitHub Actions run: [49800052895](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49800052895)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13; the suite ran 80 unit tests per job.
- Added reusable visual and audio production bible templates under `examples/`, covering visual identity, camera, silhouette, palette, animation, UI, platform budgets, sonic identity, motifs, cue/state maps, adaptive transitions, bus hierarchy, mix and target playback.
- The production pipeline and player-ready gate link to the templates and the build-bound review record.

This remains repository-level validation. It does not claim any real game's art or music has passed human review, actual listening or target-device validation.


## 0.5.0-alpha — production orchestrator and persistent project state

- Branch: `upgrade/v0.5.0-super-agent-core`
- Commit: `615d08df6cedcedaf4eec719daf833783b25f552`
- GitHub Actions run: [49813639385](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49813639385)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13; **95 unit tests per job**.
- Added the top-level `production-orchestrator` Skill, explicit single-agent default and conditional isolated-team mode.
- Added `gamedev-project-state/1`, JSON schema, example, dry-run-first project bootstrap and gate-dependency validator. The validator rejects unsupported PASS decisions, content-scale approval without its prerequisites and release approval before prior gates pass.
- Added the signature-experience standard and a showcase/adoption plan.
- Router audit: 18 total Skills (root + 17 children); 36 static positive/negative cases across 17 child Skills.
- CI validates repository contracts and bootstrap behavior only. It does **not** validate intended-host routing, true subagent execution, a full game, human playtest, art/audio sign-off or target-device performance. Those remain open gates.


## 0.5.0-alpha — end-to-end production benchmark

- Commit: `4688356748e5a238389a124151b5464d2f47b20e`
- GitHub Actions run: [49814620424](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49814620424)
- Result: **4/4 quality jobs PASS** on Ubuntu/Windows × Python 3.12/3.13; **98 unit tests per job**.
- Added a controlled comparison protocol for direct single-agent execution, the production orchestrator and a conditional specialist team.
- Added three benchmark cases: new project to playable slice, existing project takeover, and greybox to presentation-first slice; added a results CSV template.
- Added regression tests for case completeness, comparison controls and result columns.
- This validates the benchmark definitions and repository tests only. No actual model/host production benchmark or real game comparison has been run. Comparative claims remain NOT ASSESSED.


## 0.5.0-alpha — host capability routing and Lumenfall showcase

- Branch: `upgrade/v0.5.0-super-agent-core`
- Commit: `2883702cb97e9ebd72c7c48f889f2e87eff30914`
- GitHub Actions run: [49839989738](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49839989738)
- Result: **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus desktop/mobile Chromium browser smoke for Lumenfall.
- The run passed the full 104-test Python suite, Skill and routing audits, engine adapter audit, project/task/media validation and the browser journey suite.
- Added host capability routing, a timestamped capability registry contract, validator and positive/negative routing cases. Added the Lumenfall playable browser showcase with keyboard and touch controls, objective loop, signature reveal and ending/retry.
- The run above predates the subsequent CI-only commit that adds an explicit host-capability registry validation step. That newer commit requires its own run; do not attribute this earlier run to the newer workflow.
- This is repository and sample-game evidence only. No intended-host model benchmark, human art/audio sign-off, listening review, external player feedback, accessibility user study, physical-device performance or public deployment is claimed.

## CI hardening — host capability registry

- Commit: `f78eca0ff1981a6744fb86d66a010b4d0f41efac`
- Added an explicit GitHub Actions step to run `validate_host_capabilities.py` against the example registry on every matrix job.
- Validation status: awaiting the workflow run for this exact commit.


## Release-safety hardening

- Commit: `dab154e83ebb6f0a32583222561d7bf28609d743`
- Removed the legacy `publish_release` job from `.github/workflows/quality.yml`. The quality workflow now performs verification only and cannot publish the stale `v0.4.0-alpha` release as a side effect of a push.
- Added an explicit release procedure requiring a maintainer-initiated action, exact validated commit, rights/license review, artifact verification and rollback notes.
- This is a workflow-policy change. Its CI status must be read from the Actions run attached to the exact resulting commit; earlier green runs do not validate this change.

## Release-safety CI verification

- Workflow change commit: `dab154e83ebb6f0a32583222561d7bf28609d743`.
- GitHub Actions run: [49843237703](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49843237703).
- Result: **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus desktop/mobile Chromium browser smoke.
- Confirmed the quality workflow no longer contains a release-publish job. This run verifies the workflow change at the exact SHA above.
- Subsequent documentation commits record the release policy and link the manual procedure. Those later documentation commits are not covered by this run and require a fresh run before the branch is treated as fully green.


## 0.5.0-alpha — latest verified orchestrator branch head

- Exact commit: `7a866e03a3921fa501dc842cb9189905c53fc787`.
- GitHub Actions run: [49843517630](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49843517630).
- Result: **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus desktop/mobile Chromium browser smoke.
- Python suite: **105 unit tests PASS per matrix job**. Skill audit, 38-case static routing audit, adapter audit, project/task/state/capability/media validators and JSON parsing passed.
- Browser smoke: **3 passed, 3 skipped**. The skipped tests are viewport-filtered project cases; do not report them as six executed passes.
- Browser diagnostics artifact: [Lumenfall Playwright diagnostics](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49843517630/artifacts/17020203928).
- This verifies repository contracts and the Lumenfall browser sample only. Intended-host model routing, true parallel multi-agent execution, human art/audio approval, listening review, external player feedback, physical target-device performance and commercial game quality remain NOT ASSESSED.

## PR #1 base reconciliation and merge

- Reconciled the art/audio-first branch with the MIT license and current main history.
- Exact PR branch commit: `6d5f0ad45b700be30d715b28c157354db48c6812`.
- GitHub Actions run: [49846056420](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49846056420).
- Result: **4/4 Python matrix jobs PASS** on Ubuntu/Windows × Python 3.12/3.13.
- PR #1 was merged into main as [`b33e300758727c8f4b975691c25030cb8cf0b9fe`](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/commit/b33e300758727c8f4b975691c25030cb8cf0b9fe).
- PR #2 is being integrated on top of this main commit. Its resulting merge commit requires a fresh CI run; the historical green runs above do not validate that integration commit.


## M2.4 — Visual review and exploratory playtesting (implementation pending CI)

- Added `visual-review` for exact-build target/capture comparison, measurable drift triage, repair prioritization and post-fix recheck.
- Added `exploratory-playtesting` for structured routes, player friction, recovery probes and reproducible findings. The workflow explicitly distinguishes agent exploration from internal and external human playtests.
- Added four positive/negative routing cases and required Skill metadata. Updated root router, README, roadmap and Skill-audit expected counts.
- These are workflow instructions and static coverage changes. No real-project visual review, human playtest, external participant study or model-routing benchmark is claimed. CI for the resulting commit is pending.


## M2.4 — Visual review and exploratory playtesting

- Added exact-build visual capture comparison tooling, a strict visual-diff report contract, and structured playtest-session schema/validator with privacy and evidence integrity rules.
- Added agent-exploration fixture records explicitly labeled synthetic; these are validator examples, not real player research.
- Added visual-review and exploratory-playtesting Skills, positive/negative routing coverage and corresponding tests.
- Exact branch head `45ebf5dafbe92c95e962d574573b18d15f176708`; Actions run [49858039414](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49858039414): **5/5 jobs PASS**, including Ubuntu/Windows × Python 3.12/3.13 and desktop/mobile Chromium smoke. The preceding 872bbfa commit's earlier run failed because the routing test still expected 38 cases; a later commit updated the stale assertion to 42, and this exact later head passed.
- This validates repository contracts and the Lumenfall browser journey only. No real private game visual review, external human playtest, intended-host model benchmark or target-device performance test is claimed.

## M2.5 — Creative quality review (implementation pending CI)

- Added a scope-aware creative critique Skill and `creative-quality-review/1` evidence record, strict validator, synthetic example and regression tests.
- Added two routing cases and updated the root router, README and roadmap. This is an AI review workflow, not approved creative canon or proof of market/player appeal.
- New-head CI is pending; no real-project creative review or human sign-off is claimed.


## M2.5 — Creative quality review and benchmark extension

- Added `creative-quality-review` with a seven-dimension scorecard, evidence-bound `creative-quality-review/1` schema, example, validator and regression tests. It limits recommendations to three, requires player-value/identity-fit/effort/risk/simplification/validation rationale, and preserves JulyArtist-GDD-Forge as design authority.
- Extended the production benchmark from three to four cases with a deliberately simple game scenario that tests meaningful novelty versus restraint. Added human playtest, creative quality and scope discipline as explicit score dimensions.
- Updated the orchestrator's creative-review routing and benchmark results template.
- Latest verified preceding commit: `45ebf5dafbe92c95e962d574573b18d15f176708`; Actions run [49858039414](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49858039414): **5/5 jobs PASS**, 121 Python tests per matrix job.
- M2.5 exact head at time of writing: `556f142de50e90b8c57e6e649eb4ee7db6e10023`. Its own CI has not yet been returned. Do not treat the preceding run as validation of M2.5.
- No real project was evaluated by this new Skill; the example is synthetic and AI review is not human/player approval.


## M2.6 — Cross-pack content integrity (implementation pending CI)

- Added `content-integrity` Skill, normalized `content-integrity-input/1` schema, synthetic example, deterministic validator and regression tests.
- Validator checks source provenance, duplicate typed IDs, required/optional references, only explicitly declared acyclic relations, localization key parity and asset owner/registry links. It does not infer game-specific rules or rewrite content.
- Added two routing cases and updated the root router, README and roadmap. Exact commit CI remains pending.
- No real game content adapter or content pack has been validated; example is synthetic.


## M2.6 CI correction — dynamic Skill and routing counts

- Exact failing run: [Actions 49864122093](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49864122093), commit `54651ba448a3a4bd5d822f0c2d3f994bf1f2ac46`.
- Browser smoke passed. All four Python matrix jobs failed only on two stale hard-coded assertions: expected 44 routing cases instead of 46, and expected 22 total Skills instead of 23 (root + 22 child Skills). The underlying validators and remaining 139 unit tests passed.
- Correction: derive expected Skill, route, metadata, case and covered-Skill counts from the audited inventory and routing fixture. This prevents future legitimate Skill additions from breaking unrelated matrix tests solely due to stale totals.
- Correction commit: `e0d782536d3dee994f6113813afd95321da848d0`.
- Exact-head Actions run: [49869242647](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49869242647): **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus Lumenfall desktop/mobile Chromium.
- Python suite: **141 tests PASS per matrix job**. Skill audit, positive/negative routing coverage, engine adapter audit, project/task/state/capability/media validation and JSON parsing all passed.
- Browser smoke: **3 passed, 3 skipped**. The skipped cases are viewport-filtered project cases; they are not counted as passes. Diagnostics artifact: [Playwright diagnostics](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49869242647/artifacts/17034090012).
- The dynamic-count correction is verified on this exact commit. This remains repository and sample-game CI only; no model routing benchmark, real private-game audit, human art/audio sign-off, external human playtest or target-device performance test is implied.


## M2.6 — latest verified pull-request head

- Exact verified commit: `e0d782536d3dee994f6113813afd95321da848d0`.
- GitHub Actions: [49869242647](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49869242647), **5/5 jobs PASS**.
- Python: **141 tests per each of four OS/Python matrix jobs**. Browser: **3 passed, 3 skipped** (viewport-filtered); diagnostics artifact [17034090012](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49869242647/artifacts/17034090012).
- Static routing inventory: **46 cases covering 22 child Skills**; root plus children = 23 Skills.
- This exact commit is the verified PR head at the time of this report. PR #2 remains open; merge status is tracked separately.
- Repository CI does not certify real-project visual/audio quality, model-routing accuracy, external player sentiment or target-device performance.


## PR #2 merged into main

- PR: [#2 — complete-game production orchestrator and QA system](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/pull/2).
- Merge commit on main: `37cc7e83004429e38ebec311b7c824f06bb60e9d`.
- The exact executable head `e0d782536d3dee994f6113813afd95321da848d0` passed Actions [49869242647](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49869242647), 5/5 jobs, 141 Python tests per matrix job and browser smoke 3 passed/3 skipped.
- The final PR-head commit before merge only updated this validation report; the merge commit has its own CI identity and must be checked independently. No claim is made that the merge commit CI passed until that run is observed.
- Main now contains 22 child Skills (23 including the root), 46 static routing cases, the production orchestrator, visual review, exploratory playtesting, creative quality review and content integrity.


## M2.6.1 — source-byte verification hardening (CI pending)

- Added optional --source-root verification to the content-integrity validator. It resolves listed relative paths under the supplied project root, rejects paths escaping through symlinks, requires regular files and hashes actual bytes with SHA-256.
- The report distinguishes VERIFIED from NOT_REQUESTED; metadata-only inventory checks cannot be mistaken for source-byte verification.
- Added tests for correct hashes, mismatches, missing files and symlink escape. The synthetic example remains structural-only unless a matching source tree is supplied.
- Isolated on improve/content-integrity-source-verification; its own CI and PR review are required before integration.


## Latest main validation after M2.6.1

- PR #2 merged production orchestration and M2.4–M2.6 capabilities. PR #3 merged optional source-byte verification.
- Main commit: `ab9e58424bae955b3b8b1ad66c0135a27f859636`.
- Exact main CI: [49870645812](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49870645812), **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 and Lumenfall desktop/mobile Chromium.
- Feature-branch CI for PR #3: [49870183473](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49870183473), **5/5 jobs PASS**, 145 Python tests per matrix job; browser 3 passed/3 skipped.
- M2.6.1 source-byte verification is now in main. A report with source-root omitted remains explicitly `NOT_REQUESTED`; actual file bytes are only authenticated when a project root is supplied.
- Real-project adapters, human creative approval, external player sessions, target-device validation and intended-host model benchmark remain open gates.


## M3.1 — read-only project baseline and worktree safety

- PR: [#4](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/pull/4), merged into main.
- Feature commit: `2f39d42960f0d836782413e2d68f83a9c86492bb`.
- Merge commit: `c5d22dc4d5854d53ba0e63550a0423b689cd478e`.
- Feature-head CI: [49874022474](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49874022474), **5/5 jobs PASS**.
- Main merge-commit CI: [49874331963](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49874331963), **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus Lumenfall desktop/mobile Chromium.
- Python suite: **151 tests PASS per each of four OS/Python matrix jobs**.
- Browser smoke: **3 passed, 3 skipped** (viewport-filtered); skipped tests are not counted as passes.
- New audit tests use temporary synthetic Git repositories. They cover clean/dirty trees, staged/unstaged/untracked changes, an active rebase marker, existing worktrees, non-Git folders and read-only behavior.
- The audit does not inspect remote PRs/CI or run an engine.

## M3.2 — Task evidence integrity

[PR #5](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/pull/5) passed [branch CI](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49881879145) and [merge CI](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49882328206) on `f4df00ce3a4f741b43597b1311dfa54128a31861`. Both completed all five jobs. Each Windows and Ubuntu Python 3.12/3.13 job ran 163 tests. Chromium reported three passes and three viewport exclusions. M3.2 ledger tests used synthetic data.

## M3.3 — Browser evidence

[PR #6](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/pull/6) passed all five jobs in [PR CI](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49882770261) and [merge CI](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49883741239). Merge `306c250087539ff827d13e20711c7b1a564d2745` confirmed three routes, three viewport exclusions, and snapshot SHA-256 `919d1ed36ec68e2e8a9d3f713525719f823ef041f32de710743c94defffc7c7d`. Mobile coverage uses emulation.

## M3.4 and bounded repair experiments

[PR #7](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/pull/7) passed [PR checks](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49884192451) and [merge checks](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49979689150). The cross-run comparison tests used synthetic failure data.

[First Chromium repair exercise](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49979891566) reproduced a deliberately broken Escape binding. Reverting line 1 left desktop-pause failing. Reverting the binding at line 699 recovered all required routes and retained the independent edit. A fresh rerun also passed.

The optional nested Git project test passed locally on Linux with Godot 4.8.stable.official.6b1d9928d, including a source-free PCK replay. This is separate from the historical Godot 4.7.2 fixture and does not change the project version policy.

## Review follow-up exercise

The [earlier desktop and mobile run](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/50028435323) and [PR #9 merge run](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/50029759868) supplied two real capture packets. A targeted AI visual check found the last digit of the mobile objective on a second line in the first run and the complete counter on one line in the second. The follow-up comparison reported resolution for mobile-playing.png and kept the other eleven observations unassessed. This check did not involve a human panel. Multi-reviewer conflicts are exercised with synthetic inputs.


## 0.7.0-alpha consolidation candidate — 2026-12-21

- Consolidates the merged mainline through M4: PRs #1–#16 are closed and merged.
- Mainline includes 22 child Skills plus the root router (23 total), static routing coverage, art/audio-first production gates, production orchestration and persistent project state, host capability discovery, baseline/worktree safety, visual/runtime evidence, repair/build verification, offline Studio, browser and Godot Tideway generation, scoped coordination/review snapshots, and the bounded paired takeover pilot.
- Latest pre-release main commit: `bb7a1d0cf9294d2725520ed65b9a5b3042512b17`; quality run [50738073854](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/50738073854) completed successfully (5-job workflow).
- Version metadata is being aligned to `0.7.0-alpha` across VERSION, package.json, README and the root Skill.
- This consolidation does not claim the open production gates are passed: intended-host model routing, real-host secure parallel isolation, broad independently adjudicated benchmarks, human visual/audio/listening approval, representative physical-device tests and arbitrary private-game production runs remain NOT ASSESSED or pending.
- Historical `v0.6.0-alpha` remains unchanged. The new release must point to the exact post-consolidation commit and its own successful quality run.
