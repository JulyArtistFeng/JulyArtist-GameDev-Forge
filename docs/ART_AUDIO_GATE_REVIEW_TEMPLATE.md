# Art/audio gate review template

> Copy this file for each production gate review. Replace every instruction. Do not mark an item PASS without evidence from the named build. AI-generated self-review is preflight only; it is not human sign-off.

## 1. Project and build identity

- Project ID:
- Design revision / handoff ID:
- Source commit:
- Build ID / artifact hash:
- Review date:
- Platform:
- Target hardware / minimum hardware class:
- Display resolution / viewport / scaling:
- Audio output used (headphones / desktop speakers / mobile speaker / other):
- Human reviewer — visual:
- Human reviewer — audio:

## 2. Gate status

| Gate | Status (PASS / FAIL / BLOCKED / NOT ASSESSED) | Evidence path or URL | Blocker / note |
|---|---|---|---|
| Gate 0 — Approved production brief |  |  |  |
| Gate 1 — Visual and audio production bibles |  |  |  |
| Gate 2 — Golden samples |  |  |  |
| Gate 3 — Presentation-first playable slice |  |  |  |
| Gate 4 — Reusable pipeline lock |  |  |  |

Content scale is not permitted unless Gates 0–4 are PASS.

## 3. Visual scorecard

Score each applicable dimension from 1–5. A score of 4 means it meets the approved production target. A score of 3 is internal-prototype quality, not player-ready. Use N/A only with a reason and reviewer approval. Do not average away a critical failure.

| Dimension | Score (1–5 / N/A) | Evidence | Reviewer observations / defects |
|---|---:|---|---|
| Distinctive visual identity and style consistency |  |  |  |
| Silhouette, composition, hierarchy and native-size readability |  |  |  |
| Palette, contrast, materials, lighting and detail density |  |  |  |
| Animation, motion, transitions and VFX readability |  |  |  |
| UI typography, icon clarity, state differentiation and accessibility |  |  |  |
| In-game scale, camera, depth/occlusion and integration |  |  |  |
| Target-device performance and technical integrity |  |  |  |
| Rights, provenance and required disclosure |  |  |  |

Visual blockers:
- 

Visual reviewer confirms they inspected the actual named build at the declared display scale: YES / NO

## 4. Audio scorecard

Score each applicable dimension from 1–5. A score of 4 means it meets the approved production target. A score of 3 is internal-prototype quality, not player-ready. Use N/A only with a reason and reviewer approval. Do not average away a critical failure.

| Dimension | Score (1–5 / N/A) | Evidence | Reviewer observations / defects |
|---|---:|---|---|
| Recognizable sonic identity and meaningful motif development |  |  |  |
| Emotional/gameplay fit and cue-state consistency |  |  |  |
| Arrangement, transitions and seamless loop behavior |  |  |  |
| SFX clarity, variation, spatial intent and priority |  |  |  |
| Mix translation at low volume and across output devices |  |  |  |
| Mono compatibility, clipping/noise, masking and dynamic range |  |  |  |
| Bus, pause, focus, volume, mute and adaptive-state behavior |  |  |  |
| Target-device performance, rights and required disclosure |  |  |  |

Listening matrix:

| Listening condition | PASS / FAIL / NOT ASSESSED | Evidence / notes |
|---|---|---|
| Headphones |  |  |
| Desktop speakers |  |  |
| Mobile speaker |  |  |
| Mono playback |  |  |
| Low-volume playback |  |  |
| Actual target hardware |  |  |

Audio blockers:
- 

Audio reviewer confirms they listened to the actual named build/mix: YES / NO

## 5. Asset and evidence traceability

| Asset ID | Type/family | Exact file hash | Manifest status | Rights status | Review evidence |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

Required evidence:
- Approved visual production bible and visual targets:
- Approved audio production bible and cue/state map:
- Golden-sample source files and hashes:
- Matched in-game screenshots/video:
- Actual playback/listening notes:
- Test/build logs and performance captures:
- Unassessed platforms, devices or states:

## 6. Final decision

- Overall result: PASS / FAIL / BLOCKED / NOT ASSESSED
- Content scale allowed: YES / NO
- Player-facing demo allowed: YES / NO
- Outstanding blockers:
- Accepted exceptions and approving owner:
- Next required action:

A PASS requires Gates 0–4 to be PASS, every applicable critical visual/audio dimension to score at least 4, rights/disclosure to be resolved, evidence to match the exact build, and human visual and audio sign-off. If any condition is missing, do not mark content scale allowed.

## 7. Human sign-off

**Visual reviewer**
- Name / role:
- Confirmed actual build and visual inspection: YES / NO
- Decision:
- Date:

**Audio reviewer**
- Name / role:
- Confirmed actual playback and listening: YES / NO
- Decision:
- Date:

**Project owner / authorized approver**
- Name / role:
- Approved content-scale decision: YES / NO
- Date:

AI preflight notes (optional; never substitutes for the human reviews above):
- Model/tool and revision:
- Findings:
- Unverified dimensions:
