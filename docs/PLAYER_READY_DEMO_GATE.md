# Player-ready demo gate

## Scope

Applies to demos, preview builds or vertical slices presented to players, external testers, a community or a store. Internal greybox builds are exempt only when clearly labelled INTERNAL / GREYBOX. For commercial-intent projects, content expansion is additionally blocked until the art/audio production gates pass.

## Core principle

Gameplay scope may be deliberately small. Presentation quality may not be postponed when a build is offered as a player experience. Player-facing demos use production-intent visual and audio assets matching the approved direction and expected to remain reusable in the full game. No knowingly disposable art, generic temporary music or unfinished presentation with a promise to polish later.

Follow `docs/ART_AUDIO_FIRST_PRODUCTION.md` and record the decision with `docs/ART_AUDIO_GATE_REVIEW_TEMPLATE.md`. The required order is production brief → visual/audio bibles → golden samples → presentation-first playable slice → reusable pipeline lock → content scale.

## Minimum acceptance

1. **Approved direction:** current design revision, art/audio bibles, target platforms, display sizes and hardware class are recorded.
2. **Visual identity:** representative world/scene, player, important NPC/enemy, environment, UI, animation and effects follow one direction and are inspected at gameplay scale.
3. **Audio identity:** relevant music, ambience and critical cues share a coherent sonic identity; motif, transitions, loops, buses and mix are reviewed.
4. **Reusable production assets:** stable IDs, source files, import settings, editable materials/stems where available, manifests and provenance; no flattened screenshots or temporary drawings as substitutes.
5. **Complete small journey:** clean launch, first instruction, core action, meaningful feedback, outcome, retry/return and clean exit/save as appropriate.
6. **Readable and operable:** UI, text, icons, controls, safe areas and focus work at intended sizes and input modes.
7. **Stable experience:** no known blocking crash, lost progress, broken core route or severe performance issue on declared target.
8. **Actual review:** matched in-game captures, actual playback/listening review, named build and hardware, reviewer, defects and unassessed dimensions.
9. **Rights and disclosure:** required permissions, attribution, provenance and AI disclosures are resolved for all shipped assets.

## Content-scale gate

Do not expand large character, environment, level, quest, prop, UI or soundtrack inventories until:
- representative golden samples pass the visual/audio scorecards;
- the presentation-first playable slice passes on the declared target;
- reusable art and audio pipelines, templates, budgets and manifests are locked;
- no critical review item remains below the production threshold;
- a human reviewer has signed off the actual in-game visuals and actual mix.

A small internal greybox can continue for isolated mechanic or technical-risk tests. It does not pass the content-scale gate.

## Gate decision

- PASS: required criteria have evidence on the named build/target and required sign-offs exist.
- FAIL: exercised criterion contradicts acceptance.
- BLOCKED: required tool, asset, authorization or target unavailable.
- NOT ASSESSED: no valid evidence collected.

A screenshot cannot prove interaction. Headless run cannot prove rendering or audible output. Generated media cannot prove production readiness. CI fixture cannot prove full game quality. AI self-review is not final human sign-off.

## Allowed exception

Temporary assets are acceptable only for explicitly internal greybox scope. Label disposable assets and do not describe the build as a public demo, approved presentation slice or passed content-scale gate.
