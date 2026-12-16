# Player-ready demo gate

## Scope
Applies to demos, preview builds or vertical slices presented to players, external testers, a community or a store. Internal greybox builds are exempt only when clearly labelled INTERNAL / GREYBOX.

## Core principle
Gameplay scope may be deliberately small. Presentation quality may not be postponed when a build is offered as a player experience. Player-facing demos use production-intent visual and audio assets matching the approved direction and expected to remain reusable in the full game. No knowingly disposable art, generic temporary music or unfinished presentation with a promise to polish later.

## Minimum acceptance
1. Coherent visual identity: representative world/scene, player, important NPC/enemy, environment, UI and effects follow one direction and are inspected at gameplay scale.
2. Coherent audio identity: relevant music, ambience and critical cues are selected/produced, routed and reviewed.
3. Reusable production assets: stable IDs, source files, import settings and provenance; no flattened screenshots or temporary drawings as substitutes.
4. Complete small journey: clean launch, first instruction, core action, meaningful feedback, outcome, retry/return and clean exit/save as appropriate.
5. Readable and operable: UI, text, icons, controls, safe areas and focus work at intended sizes and input modes.
6. Stable experience: no known blocking crash, lost progress, broken core route or severe performance issue on declared target.
7. Honest evidence: exact build/revision, launch route, captures, audio listening review, hardware and unassessed dimensions.

## Gate decision
- PASS: required criteria have evidence on named build/target.
- FAIL: exercised criterion contradicts acceptance.
- BLOCKED: required tool, asset, authorization or target unavailable.
- NOT ASSESSED: no valid evidence collected.

Screenshot cannot prove interaction. Headless run cannot prove rendering or audible output. Generated media cannot prove production readiness. CI fixture cannot prove full game works.

## Allowed exception
Temporary assets are acceptable only for explicitly internal greybox scope. Label disposable assets and do not describe it as a public demo or a passed presentation gate.
