---
name: exploratory-playtesting
description: "Plans and runs structured exploratory play sessions to discover player friction, confusing feedback, dead ends and route-breaking defects, then turns observations into reproducible evidence and prioritized work. Use for first-session, usability, exploratory QA or milestone playtesting. Not for claiming statistical user research, replacing automated tests, or changing approved game rules."
---

# Exploratory Playtesting

## Purpose

Find problems that scripted acceptance tests often miss: unclear goals, invisible affordances, weak feedback, confusing navigation, excessive friction, soft locks and recoveries players cannot discover.

## Required inputs

- Exact runnable build and supported input/device context.
- Approved player journey, design constraints and acceptance criteria.
- Save/reset procedure and a safe test profile.
- Permission to run the game and record the required evidence.

If no build or safe reset exists, prepare the plan and mark execution BLOCKED. Never imply that a written plan is a completed playtest.

## Procedure

1. **Define the session question.** Examples: can a first-time player discover the next action; does the boss telegraph communicate a counter; can a player recover from a failed attempt? Keep one primary question per session.
2. **Bind the build and context.** Record exact commit/build, device, OS, display, input, locale, accessibility settings, save state, session duration and test operator. Do not mix observations from different builds.
3. **Choose a route.** Include a normal route, one plausible alternate route, one boundary/negative route and a recovery route. Select cases based on player risk, not arbitrary completeness.
4. **Start from a clean player state.** Use a fresh profile or documented reset. Do not seed hidden knowledge unless the session explicitly studies returning players.
5. **Observe before explaining.** For a comprehension/usability session, do not coach the player through the intended action. Record what they try, what they believe is happening, hesitation, repeated inputs, backtracking and abandonment. Separate observed behavior from inferred motivation.
6. **Capture evidence proportionately.** Record timestamps or event order, screenshots/clips, input sequence, relevant logs and save snapshots where authorized. Minimize personal data. For AI-driven exploration, label it simulated/agent exploration, not human playtesting.
7. **Probe resilience.** Test pause/resume, interruption, duplicate input, scene transition, death/failure, retry, save/load and leaving/re-entering where relevant. Stop before destructive or irreversible actions without authorization.
8. **Log findings immediately.** Each finding includes build, route, preconditions, exact steps, expected behavior, actual behavior, frequency/consistency, severity, evidence and whether it reproduces on a clean reset.
9. **Separate observation from diagnosis.** Report the player-visible symptom first. Hypotheses about code/design causes are explicitly labeled and validated by debugging or design review.
10. **Prioritize and retest.** Prioritize progression blockers and data loss first, then comprehension/control failures, repeated friction, then polish. Create bounded tasks with acceptance checks. After repair, replay the same route and one adjacent route on the new exact build.
11. **Close the loop.** Report sessions attempted/completed, routes covered, findings, unresolved risks, retest results and untested populations/devices. Never generalize one agent run into broad player sentiment.

## Finding severity

- `critical`: progression blocked, save/data loss, exploit or unsafe external action.
- `high`: core goal or control is not discoverable/usable; repeated crash or soft lock.
- `medium`: significant confusion, friction or recoverable route break.
- `low`: cosmetic or infrequent annoyance.

## Output

A session record, route matrix, observation log, reproducible issue list, severity rationale, evidence index, retest status and explicit limitations. Distinguish:
- `agent_exploration`: scripted or AI-controlled probing;
- `internal_playtest`: team member play session;
- `external_human_playtest`: actual participant session with consent and appropriate privacy handling.

## Boundaries

- Do not invent participant quotes or sentiment.
- Do not claim statistically significant usability findings from a tiny or simulated sample.
- Do not alter design canon to make a test easier; escalate conflicts.
- Do not capture personal information or publish session recordings without permission.
- Automated route success does not prove a first-time human understands the game.
