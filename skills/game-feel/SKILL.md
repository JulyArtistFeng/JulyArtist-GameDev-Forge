---
name: game-feel
description: "Improves working game interactions through timing, animation, camera response, hit feedback, particles and sound cues. Use when actions feel weak, weightless, delayed or unclear. Not for changing core mechanics, unrelated input bugs or composing the audio mix."
---

# Game Feel

## Purpose
Make a correct action understandable, responsive and satisfying without changing approved rules or obscuring play.

## Required inputs
- Working interaction and expected input/state/result sequence.
- Target input devices, camera behavior, animation and accessibility constraints.
- Repeatable route or capture for before/after comparison.

## Procedure
1. Play the interaction. Identify whether the weak moment is anticipation, input response, contact, confirmation, recovery or cancellation.
2. Record a baseline: response timing if instrumented, animation, camera, sound, effect and ambiguity. Do not invent latency measurements.
3. Choose the smallest feedback change: easing, anticipation, hit-stop, recoil, knockback, camera impulse, particles, flash, UI or coordinated sound.
4. Keep feedback outside authoritative collision/gameplay state unless design requires otherwise. Ensure hit-stop/pause does not break timers or input.
5. Tune intensity/duration in the real scene. Preserve telegraphs, readability, accessibility and performance.
6. Provide reduced shake/flash options where needed; never rely on rapid full-screen flashes for essential information.
7. Replay ordinary, early, late, missed and repeated inputs. Compare equivalent before/after builds.
8. Check neighboring actions and recovery so stronger cues do not hide cancellation, damage or repeated input.
9. Record evidence. Without human playtest, label conclusions internal review, not player feedback.

## Output
Focused feedback change, settings, before/after captures, tested inputs, accessibility notes and remaining risks.

## Boundaries
- Do not alter damage, movement, timing windows or balance without approval.
- Do not add effects merely because they are available.
- Do not claim improved player satisfaction without observed player evidence.
