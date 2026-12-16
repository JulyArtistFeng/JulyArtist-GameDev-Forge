# Playtest evidence contract

## Purpose

A playtest report is a record of a particular build, environment, route and observer. It is not a claim that the game is fun, that all players agree, or that a simulated agent represents a human.

The portable record is \`playtest-session/1\`. Validate it with:

\`\`\`sh
python scripts/validate_playtest_session.py examples/playtest-session.json
\`\`\`

The checked-in example is deliberately synthetic. It demonstrates the contract only; its fixture URLs, build ID and observations are not real gameplay evidence.

## Session types

- \`agent_exploration\`: scripted or AI-controlled route probing. Operator kind must be \`agent\`; participant and consent are null. Never call this a human playtest or use it to infer player sentiment.
- \`internal_human\`: a team member plays the build. Operator kind is \`team_member\`; do not create an external participant identity.
- \`external_human\`: a real external participant. Use a pseudonym only, record the participation notice/consent version, and set recording consent explicitly. Recording references are invalid unless recording permission is true.

Do not store real names, emails, account identifiers, private messages or unnecessary personal data. Keep raw recordings in an access-controlled location; the record should contain only approved evidence references. Obtain appropriate consent and follow applicable privacy and research requirements before collecting or sharing participant data.

## Required evidence binding

Every session pins:
- repository, full 40-character source commit and exact build ID;
- platform, device, OS, input method, locale and accessibility settings;
- start/end timestamps with timezone;
- one explicit evaluation question;
- routes classified as normal, alternate, boundary or recovery;
- observed steps with expected and actual outcomes, result and timestamp offset;
- findings with severity, reproduction steps, frequency and evidence references;
- outcome and limitations.

A finding must point to an observed route step and at least one evidence reference. Keep the player-visible observation separate from the optional diagnosis hypothesis. The validator checks structure and references; it does not authenticate that a game was launched or that a recording exists.

## Player-experience review

Use the session to review these dimensions separately, with a 1–5 rating only when there is evidence:
1. Goal clarity — can the player tell what they are trying to do and what changed?
2. Affordance discovery — can they find the next action without coaching?
3. Control comprehension — do input mapping, focus, cancellation and feedback behave as expected?
4. Feedback quality — are success, failure, damage, progress and state changes legible and appropriately timed?
5. Pacing and cognitive load — does the route introduce information and decisions at a manageable rate?
6. Challenge fairness — are danger, failure conditions and counter windows communicated before they matter?
7. Recovery — can the player understand and execute retry, undo, resume or save/load recovery?
8. Accessibility — can essential information be perceived and operated under the declared settings?
9. Cohesion and delight — do presentation, animation, sound and interaction support the same game identity?

Do not calculate one average score. A progression blocker, data loss, inaccessible essential control or unreadable critical cue cannot be averaged away by high polish scores. Record \`not_assessed\` when evidence is missing. Distinguish observed behavior, evaluator interpretation and design hypothesis. A design-rule conflict returns to JulyArtist-GDD-Forge; do not change canon to improve the scorecard.

## Reporting boundary

One agent run can expose a defect; it cannot establish broad usability or player sentiment. A small internal sample is formative, not statistically representative. External feedback claims require actual consenting participants, a disclosed method, the relevant sample and limitations. Report untested devices, player populations and accessibility configurations explicitly.
