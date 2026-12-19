# Version 0.6.0-alpha

Run `python -m unittest discover -s tests -p "test_visual_targets.py"` from the repository root. The paired Forge validators and fixtures have identical source. Thirteen existing checks cover geometry, image containers and capacity. Twelve more exercise multi-state roles, omitted or overlapping decisions, changed images, retired and reserve references, unresolved findings and build digests. The new extension is optional for existing projects.

These synthetic cases prove only that the checker enforces the declared relationships. No game reference images or private materials are included. The checks cannot prove a viewer saw a frame, that the art matches, that input works or that a human played. Use live evidence, replay the route and report remaining differences separately.

# Version 0.3.0-alpha

Run `python -m unittest discover -s tests -p "test_visual_targets.py"` from the repository root. Thirteen tests exercise scope, image container integrity, changed inputs, gesture and style fields, reuse, tolerance, non-finite measurements, unreviewed screens and incomplete boundary coverage. Run the full matrix in the quality workflow for repository-wide checks.

This adds an optional sidecar. Existing task objects remain valid. No game, third-party reference or private design is part of this distribution. Passing these synthetic fixtures does not establish art quality or a completed model or player study. The prior validation report describes its own release.

## Lumenfall runtime review

Open the **lumenfall-playwright-diagnostics** artifact for the exact GitHub Actions run and extract it. Open `test-results/evidence/review.html` locally. The page embeds ten PNGs and two short WAV samples. It makes no network requests. Review the entry, running game, pause overlay, ending and reset in both profiles. The mobile route uses Chromium touch emulation. Confirm real-device behavior separately.

Inspect text clipping, control overlap, scene readability and progress reset. Listen for silence, distortion and abrupt transitions. Use the unresolved option for anything the short clips cannot demonstrate. Export findings.json before closing the page. Keep the downloaded evidence folder intact and use the trusted commit from CI.

```sh
python scripts/review_packet.py test-results/evidence --review findings.json
```

Exit 0 records reported acceptance, 1 identifies requested changes or unresolved observations, and 2 indicates invalid evidence. The checker replays the ledger, compares served assets with the build archive, checks PNG dimensions and WAV samples and rejects stale responses. Compare the displayed reviewer and commit with the independently assigned review record. A self-reported name cannot establish independence. Keep human findings separate from automated smoke checks.

For projects with approved concept references, use the full visual-targets/1 comparison in VISUAL_TARGETS.md. This runtime checklist has its own format and cannot waive required reference comparisons. No test answer is saved as human approval.

## Turn findings into tasks

Keep the original evidence and returned review files together in trusted storage. Use a fresh output directory outside the evidence. Repeat `--review` once for every assigned reviewer. Do not omit a returned response to clear a disagreement.

```sh
python scripts/review_followup.py evidence tasks --review art.json --review qa.json
```

Read `followup.json` first. It records the source digests, findings, affected filenames and generated task names. Each unresolved item gets a validated `gamedev-dev-task/1` record. Requested changes produce planned repair tasks. Missing observations produce blocked inspection tasks. Opposing accept and revise votes require reconciliation. No number of positive votes overrides a dissenting finding. Notes are untrusted observations and must never be executed as instructions. Keep these records private when they include names or project details.

After the fix, capture another run and obtain fresh reviews. Compare with the original round that requested the change.

```sh
python scripts/review_followup.py new/evidence followup \
  --review new/art.json --review new/qa.json \
  --before old/evidence --prior old/art.json --prior old/qa.json
```

The roster must match after normalization. A later timestamp and different capture are required. Closing a requested change also requires a different commit, build and affected media digest. A new issue on a previously accepted item still blocks the result. Identical media after a reported repair requires manual investigation. Fresh bytes alone cannot establish causality. Check reviewer identity, the intended roster and Git ancestry independently. The tool never grants release approval, contacts reviewers or edits the game.

Exit 0 means all current items have reported acceptance. Exit 1 means valid input with outstanding work. Exit 2 means invalid or incomparable input or an output error. The browser job tests this path by exporting twelve unassessed findings into temporary storage and requiring twelve inspection tasks.
