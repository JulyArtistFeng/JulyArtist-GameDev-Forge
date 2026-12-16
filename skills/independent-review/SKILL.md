---
name: independent-review
description: "Conducts a read-only review from a fresh isolated context, including blind reconstruction of approved requirements and adversarial checks. Use for independent assurance or high-risk milestones. Not for self-review in the implementer's context or silently fixing findings."
---

# Independent Review

## Purpose
Find omissions, regressions and design-to-implementation drift that the implementation author may miss. Independence is a property of the setup, not a label for ordinary self-checking.

## Required inputs
- Exact source revision/build and approved handoff or requirements.
- Change diff, relevant tests and acceptance criteria.
- Fresh session, separate reviewer or isolated worktree if independence is claimed.

## Procedure
1. Record scope, baseline, target revision and intended behavior. Do not substitute the implementer's conclusions for source evidence.
2. When possible, give the reviewer approved handoff and repository instructions before exposing implementation plans. Ask it to reconstruct behavior, dependencies, acceptance and recovery independently.
3. Compare reconstruction with tasks, changed files and observed behavior. Identify omitted units, altered behavior, stale assumptions and untested requirements.
4. Inspect diff read-only. Trace high-risk paths through state, persistence, lifecycle, recovery, input, visuals and audio as relevant.
5. Challenge plausible wrong implementations with tests/repros. A finding is verified only when an observed command/result or code path supports it; unexecuted concerns remain risks.
6. Check evidence belongs to exact revision/build and test runner can fail.
7. Report severity, requirement ID, file/symbol, evidence, impact and smallest remedy. Separate verified findings, risks and questions for JulyArtist-GDD-Forge/user.
8. Do not modify implementation. Return findings for a separate fix and rerun.

## Independence
- A reviewer who saw implementation rationale or prior review output is not blind.
- Without separate session/reviewer/worktree, label same-context review; do not claim independent verification.
- No findings does not prove correctness; state tested scope and blind spots.

## Output
Review setup/independence, reconstructed requirement map, findings, risks, omitted/changed units, commands/evidence and next actions.

## Boundaries
- Read-only: never commit, push, merge or fix findings.
- Do not invent test output or player feedback.
- Do not approve design deviations reserved for user/JulyArtist-GDD-Forge.
