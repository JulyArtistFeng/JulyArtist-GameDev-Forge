---
name: visual-review
description: "Reviews visual targets against exact-build captures, identifies measurable drift, prioritizes corrections and verifies the repaired result. Use for visual regression, screenshot comparison, composition, readability, animation-frame review or art integration QA. Not for inventing or approving design canon, claiming artistic quality from hashes, or replacing human art direction."
---

# Visual Review

## Purpose

Turn visual intent into a repeatable inspect–diagnose–repair–recheck loop. The goal is not pixel identity: preserve approved style and composition while distinguishing meaningful player-facing drift from harmless rendering variation.

## Required inputs

- Approved visual direction and the relevant `visual-targets/1` sidecar or equivalent project-native targets.
- Exact source revision, build identity, capture environment, viewport, scale, camera and game state.
- Original target images and actual runtime captures, with provenance and permission status.
- Relevant accessibility, platform and performance constraints.

If a target is missing, stale or conflicts with approved design, stop the affected comparison and request a design-side resolution. Do not invent a new target.

Review every declared subject and role in each applicable state. Compare detail crops and complete frames. A close bounding box cannot clear the wrong silhouette, typeface or accessory. Record mismatches, repair shared sources and recapture every affected appearance. See [visual targets](../../docs/VISUAL_TARGETS.md#carry-a-design-through-every-appearance).

## Procedure

1. **Bind the review.** Record repository revision, build hash, engine/runtime version, platform, viewport, render scale, camera, locale, input method, state/route and capture timestamp. Keep target and runtime images separate.
2. **Select meaningful states.** Cover the player-facing route, not only the title screen: initial, typical, peak occupancy, first overflow, error/empty, interaction, transition, failure/recovery and the most visually demanding moment when applicable.
3. **Capture consistently.** Use the real game entrypoint and repeatable state setup. Match viewport, camera, zoom, locale and input state. Capture moving elements as short clips or sampled frames; a still image cannot prove animation quality.
4. **Inspect at three scales.** Thumbnail: hierarchy and focal point. Native resolution: typography, edges, silhouettes and detail. Interaction scale: hit regions, focus, touch targets and clipping. Compare color, composition, camera, scale, alignment, readability, contrast, motion, occlusion and effects separately.
5. **Measure where possible.** Use anchors, bounding boxes, safe areas, text/glyph bounds, spacing, icon ink size, silhouette occupancy and layout tolerances. Record the measurement method and uncertainty. Use image diffs only as triage: normalize known nondeterminism and do not let a pixel score override a human-visible defect.
6. **Classify every finding.** `blocker` (wrong/missing state, unreadable or unusable control, severe clipping), `major` (clear hierarchy/style/scale drift), `minor` (polish), or `accepted_variance` (documented platform/rendering difference). Attach target/capture pair, location, expected result, observed result, severity and reproduction route.
7. **Prioritize by player impact.** Fix blockers first, then repeated major drift, then minor polish. Trace each issue to the responsible layer (art source, import, layout, camera, shader, animation, UI or runtime state). Avoid speculative global restyling.
8. **Create bounded repair tasks.** State the hypothesis, expected visual change, files/systems, risk, acceptance threshold and rollback. Preserve the approved art bible and visual targets. Return design-direction conflicts to JulyArtist-GDD-Forge/user.
9. **Rebuild and re-capture.** Use the same route and conditions. Verify the specific finding and inspect neighboring states for regressions. Re-run responsive, localization and occupancy boundaries affected by the change.
10. **Report honestly.** Bind each result to the exact build. Mark visual inspection by AI, human art-direction review, physical-device review and accessibility user review separately. If image viewing, runtime capture or required display is unavailable, report BLOCKED/NOT ASSESSED.

## Output

A review record with:
- exact build and environment identity;
- target/capture references and hashes;
- states and routes covered;
- findings with severity, measurements, evidence and reproduction;
- repair tasks and post-fix comparison;
- accepted variances and untested dimensions;
- separate AI inspection and human approval verdicts.

## Boundaries

- Hash equality proves byte identity only, not quality, authorship or permission.
- A structural manifest audit does not view the image.
- A synthetic fixture does not prove a real game was captured.
- Do not claim pixel-perfect comparison if no aligned image comparison ran.
- Do not approve generated art, fonts, logos or third-party assets for commercial use without rights review.
- Never flatten a live interface into a screenshot to make the comparison pass.
