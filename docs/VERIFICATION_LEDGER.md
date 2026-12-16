# Verification evidence ledger

Use this check for a single build and a single task. Start with a trusted, frozen evidence directory. Select the tested commit and build SHA-256 independently from the build system. The task baseline may predate the tested revision.

1. Save the build file in the evidence directory. Save UTF-8 `revision.json` at its root with exactly two fields, `commit` (full lowercase Git SHA) and `build_sha256` (lowercase SHA-256 of the build file).
2. Record a separate nonempty artifact for each observation in the existing dev task. Set its path and SHA-256. Include the build file, revision.json and any other dependencies as path and SHA-256 pairs in each record's `inputs`. Hash the actual bytes, including line endings. Keep all paths relative to the directory. Avoid links.
3. Reference the evidence IDs from the corresponding acceptance criteria. Any nonpassing record in this submission blocks the check, including unreferenced failures.
4. Run the following command from the repository with the expected values supplied by your build system.

```sh
python scripts/verify_task_evidence.py task.json evidence/ --commit "$COMMIT" --build-sha256 "$BUILD_SHA256"
```

The JSON ledger binds the raw task digest, expected commit and build digest to per-criterion coverage and per-record errors. Exit 0 means all declared files matched and all criteria reference passing records. Exit 1 means blocked coverage, missing or changed bytes, or a nonpassing record. Exit 2 means invalid arguments, task or root. The command never changes task status.

A matching checksum cannot authenticate the author, prove the build came from the commit, or prove a test ran. Inspect the logs and actual player journey separately. Use an isolated snapshot without concurrent writers. This reader does not sandbox hostile filesystems.

## Recheck the Lumenfall run

In GitHub Actions, a successful `npm run test:browser` runs a post-test check. It requires the desktop journey, desktop pause/resume and emulated mobile touch cases to pass on their intended projects in a single attempt. A required skip, retry or duplicate fails the job. Viewport exclusions do not count as passes.

The check compares the three served files with Git, packages those bytes as a deterministic ZIP, and records the Playwright JSON report against each named criterion. Find the evidence directory in the existing **lumenfall-playwright-diagnostics** artifact. Use the commit and build digest printed by the browser job for the command above, with `evidence/task.json` as the task. Pull request jobs can test GitHub's temporary merge commit. Use the checkout SHA from that run.

The ZIP is a snapshot of the served files taken after the test. No release is published. Local runs still produce the JSON report but skip the Actions-specific bundle. Mobile coverage is Chromium emulation only.

## Investigate a failed route

Run `npm run test:browser` with Python 3.12+ and the pinned Playwright installation. On Actions, the runner writes `diagnosis.json` beside the raw JSON report even if Playwright fails after producing the report. Look up the route, spec line, viewport, attempt outcomes and attachment names. Use the matching trace or screenshot for investigation. No report means there is no diagnosis. A nonzero test exit still fails CI.

After a scoped fix, rerun CI. Extract the evidence directories from the failed and successful diagnostics into separate folders. Run the following from the repository.

```sh
python scripts/lumenfall_recheck.py old/evidence new/evidence
```

A successful comparison reports the recovered routes. It requires an observed failure or timeout, a later run on a different commit, unchanged browser spec, configuration and package manifest, first-attempt passes on all required routes, and a matching new ledger. A blocked comparison exits 2. Changed tests need independent review. Compare trusted CI artifacts only. This check cannot authenticate artifacts, prove ancestry or determine the root cause.
