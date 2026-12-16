# Signature experience standard

## Purpose

Give a game a memorable first impression and a distinctive player experience without confusing spectacle with quality. This standard applies to presentation and implementation. Game rules, core mechanics, narrative canon and scope remain owned by JulyArtist-GDD-Forge/user.

## The four moments to design and verify

### First 10 seconds — Identity

The player should immediately sense what kind of world this is and what makes it recognizable.

Review:
- composition, silhouette, palette, lighting and motion;
- a coherent first musical/ambient impression;
- readable title, first objective or interaction prompt;
- a clear focal point without clutter;
- stable frame pacing and legibility at the smallest target viewport.

### First 60 seconds — Agency

The player should understand one meaningful action and receive clear, satisfying feedback.

Review:
- input is discoverable and responsive;
- state change is visible and understandable;
- animation, camera, VFX, UI and sound reinforce the same event;
- failure, cancel and recovery are legible;
- no essential information is conveyed only through colour, sound or motion.

### First 3–5 minutes — Core loop

The player should experience a small but complete version of the game's promise.

Review:
- a short route from introduction to action to consequence;
- one meaningful choice, challenge or discovery already approved in the design;
- an outcome and recovery/retry path;
- enough variation to demonstrate the core loop, not a long tutorial;
- no placeholder assets, temporary music or dead-end progression in a player-facing slice.

### One signature moment — Recall

Choose one moment that players can describe or remember: a reveal, transformation, encounter, traversal beat, musical change, environmental interaction or other approved design moment.

The moment must:
- emerge from the game's identity rather than generic spectacle;
- be supported by art, animation, sound, UI and timing as appropriate;
- remain readable and accessible;
- respect performance budgets;
- be reproducible in a named build and captured without misleading edits.

Do not add gratuitous particles, camera shake, bloom, flashing, loudness or interface clutter to manufacture excitement.

## Review scorecard

Score applicable dimensions 1–5 against the approved project direction. A 4 means it meets the intended player-facing target; 3 is internal prototype quality; 1–2 requires rework. Do not average away a critical failure.

| Dimension | Review question |
|---|---|
| Distinctive identity | Could a player recognize this game's visual/audio language rather than mistake it for generic assets? |
| Immediate clarity | Does the first frame tell the player where to look and what matters? |
| Agency and feedback | Does an ordinary input produce understandable, satisfying and correctly timed feedback? |
| Cohesion | Do world, character, UI, animation, music and SFX feel like one authored game? |
| Signature moment | Is there at least one approved, memorable moment in the short journey? |
| Shareable proof | Is there a truthful screenshot or short gameplay clip that demonstrates the real experience? |
| Accessibility | Are essential cues readable without relying on a single sensory channel? |
| Performance | Does the actual build meet the declared workload and device budget? |
| Reusability | Can the approved assets and cues be reused in the full game without planned replacement? |

For a public vertical slice, critical dimensions must score at least 4 and have evidence. Visual/audio and performance sign-off must be performed on the actual build/target. Human playtest is required before claiming that the experience is broadly compelling.

## Fast proof-of-quality workflow

Keep the first proof deliberately small:
1. One representative scene or play space.
2. One player/actor and one meaningful interaction.
3. One visible state change with complete animation/UI/audio feedback.
4. One approved signature moment.
5. One complete 3–5-minute route including result and recovery.
6. One matched screenshot and one uncut gameplay capture from the exact build.
7. A short evidence-backed review with defects and next actions.

This is a quality probe, not a promise that a complete commercial game can be generated in minutes. The purpose is to expose weak direction and integration early, before the project multiplies content.

## Creative escalation

If the experience lacks a compelling hook:
- identify whether the issue is visual identity, input feel, audio identity, readability, pacing or missing game-design novelty;
- implement presentation improvements only when they preserve approved behavior;
- prepare a small alternative/proposal for JulyArtist-GDD-Forge when a new mechanic, narrative beat, progression rule or content-scope change is needed;
- record the decision and do not treat a proposed idea as approved canon.

## Evidence

Bind the scorecard to:
- design revision and source commit;
- build ID and target hardware/display/audio output;
- first-frame and first-interaction captures;
- actual route recording and audio/listening notes;
- score, reviewer, defects and unassessed dimensions.

AI self-review is useful preflight. It is not human player feedback or final commercial sign-off.
