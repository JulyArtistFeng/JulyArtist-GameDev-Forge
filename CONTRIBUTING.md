# Contributing

## Scope and authority

- Keep the core engine-, language-, platform-, model- and vendor-neutral.
- Keep GDD-Forge as the design authority. Do not duplicate GDD authoring or silently alter approved design.
- Preserve stable contract identifiers unless a versioned migration is explicitly proposed.
- Engine-specific instructions belong in optional adapters and must not leak into the root router.
- Do not copy upstream code, Skill text, prompts, personas, assets or branding. Record source, commit, license and the independently adapted method in the research ledger.

## Required checks

Run all commands from the repository root before submitting changes:

```sh
python -m compileall -q scripts tests
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/audit_skills.py
python scripts/audit_scenarios.py
python scripts/audit_adapters.py
python scripts/probe_project.py <project-root>
python scripts/validate_dev_task.py examples/dev-task.json
```

## Skill changes

Every Skill needs positive and negative routing coverage, explicit inputs, executable steps, outputs, acceptance evidence, recovery and escalation rules. Avoid vague agent personas and tool assumptions.

## Adapter changes

Follow `docs/ENGINE_ADAPTER_CONTRACT.md`. Record exact version policy, official version-matched references, clean-checkout and negative-test procedures, and honest runtime status. Never promote an adapter to runtime-verified based only on static tests.

## Evidence and claims

Report what ran, on which commit and environment, with exit codes and artifact paths. Keep `BLOCKED`, `NOT ASSESSED`, `FAIL` and `PASS` distinct. Do not report a build, runtime journey, visual/audio review or device test as complete unless it actually ran.
