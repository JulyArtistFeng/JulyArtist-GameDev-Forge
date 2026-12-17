# Repair, build and capture checks

## Repair one Lumenfall regression

Install the pinned browser tools as described in the README. Use two trusted UTF-8 game.js snapshots and a fresh output path. The browser executes both scripts in a temporary project, so use an isolated runner without secrets.

```sh
python scripts/lumenfall_repair.py good/game.js broken/game.js diagnostics/new-run
```

The runner uses the current HTML, CSS, browser spec and configuration. It requires a reproducible named failure and a green baseline. It tries reverting one changed block at a time, up to four blocks. Only one candidate may pass. A second run must also pass before it writes game.js and candidate.patch in the output folder. The source checkout stays unchanged. Inspect plan.json, trial logs, reports and the patch before integration. If a block includes intentional changes, split it before running. Ambiguous failures and unrelated infrastructure problems require investigation.

The standard Actions browser job exercises this on an injected pause regression and checks that an independent edit survives. The drill uses zero retries. A passing drill demonstrates bounded rollback on this fixture only.

## Run a trusted Godot project

Use a clean disposable host with the exact approved editor and a tracked export preset. The editor runs project code including plugins. This is filesystem isolation, not a security sandbox. Supply a new output directory outside the project. The example uses the Linux fixture's version and success signal. Substitute the approved project values.

```sh
python scripts/godot_pack_check.py path/to/project /tmp/build-check \
  --editor godot --version 4.8.stable.official.6b1d9928d --preset Linux --marker PROBE_READY
```

Only committed HEAD bytes are used. The snapshot rejects links, submodules and tracked .godot caches. Materialize external dependencies separately before choosing this path. Do not use this check for LFS pointer checkouts or projects requiring external credentials. The project must print the exact marker after its own smoke assertions within 300 frames. Version, import, startup, pack export and isolated replay logs are recorded with SHA-256 in report.json. The temporary source copy is removed before replay. The pack requires a compatible runtime. Native binaries, platform signing, distribution and real device tests remain separate.

For a reproducible fixture, set FORGE_GODOT_VERSION to an approved exact version and optionally FORGE_GODOT to its executable, then run the test below. Without the version the engine test is explicitly skipped.

```sh
FORGE_GODOT_VERSION=4.8.stable.official.6b1d9928d python -m unittest discover -s tests -p test_godot_pack_check.py
```

## Inspect runtime output

The Actions browser job stores desktop and emulated mobile PNG and mono WAV samples alongside capture.json under test-results/evidence. It runs the same three game assets through intercepted requests. The analyser taps the master signal without replacing the output. The checks detect a near-blank canvas, a silent or out-of-range sample and page errors. Each profile records 60 frame intervals, median and p95, a browser-reported JavaScript heap snapshot when available and asset hashes.

These are short headless samples. Browser scheduling and shared CI load affect frame times. Heap size excludes native and GPU memory. Review the files and repeat on target devices before drawing aesthetic, mixing or hardware conclusions.

## Resume work at a verified commit

Use a trusted repository with a clean root and committed .gamedev-forge/project.json. Commit the referenced design manifest, production files and gate evidence. Keep secrets and private assets out of public repositories. Save the checkpoint in trusted storage outside the checkout.

```sh
python scripts/project_checkpoint.py save ./project ./milestone.json
python scripts/project_checkpoint.py verify ./project ./milestone.json
python scripts/project_checkpoint.py reopen ./project ./milestone.json --destination ./previous
```

Save and verify report the current stage, task lists, blockers, next unresolved gate, commit and file digests. The record is unsigned. Compare against trusted storage. A changed HEAD fails verification. Use reopen only when a separate detached Git worktree is appropriate. It requires a new external directory and leaves the source branch in place. It does not reset, overwrite, commit, push or certify a release. Missing, dirty or conflicting state calls for read-only inspection.
