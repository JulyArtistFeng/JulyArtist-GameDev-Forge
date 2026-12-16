# JulyArtist-GameDev-Forge 0.4.0-alpha validation report

**Status:** the initial upgrade commit passed the repository CI matrix. This evidence is tied to that exact commit; any later commit must be revalidated.

## Verified commit and run

- Commit: `5bf91fcd8a76b5d1a6deadf325d76f605f19c296`
- Branch: `upgrade/v0.4.0-game-production-skills`
- GitHub Actions run: [49773624366](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49773624366)
- Matrix: Ubuntu and Windows × Python 3.12 and 3.13.
- Result: **4/4 quality jobs PASS**.
- All jobs completed compile, unit tests, Skill audit, routing coverage audit, engine adapter audit, read-only project marker probe, dev-task validation, art/audio manifest example validation and JSON parsing.
- The release-publish job was skipped as expected: this was a pull-request branch, not an authorized release push to `main`.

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


## 0.5.0-alpha — latest branch-head verification

- Exact branch-head commit: `7a866e03a3921fa501dc842cb9189905c53fc787`.
- GitHub Actions run: [49843517630](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49843517630).
- Result: **5/5 jobs PASS** — Ubuntu/Windows × Python 3.12/3.13 plus Lumenfall desktop/mobile Chromium smoke.
- Python suite: **105 tests PASS** in each Python matrix job. Skill audit, 38-case static routing coverage audit, adapter audit, project probe, task/state/capability/media manifest validators and JSON parsing passed.
- Browser smoke: **3 passed, 3 skipped**. The 3 skipped cases are project-filtered tests for the opposite viewport; desktop and mobile each ran the relevant journey. Do not describe this as six executed passing tests.
- Browser artifact: [Lumenfall Playwright diagnostics](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49843517630/artifacts/17020203928).
- This is repository CI and a browser showcase only. Intended-host routing, human art/audio sign-off, listening review, independent external player feedback, physical target-device performance and a commercial game build remain NOT ASSESSED.
- Release safety: CI is verification-only; no tag, GitHub Release or deployment is created by a quality pass.
