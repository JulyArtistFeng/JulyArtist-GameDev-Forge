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
