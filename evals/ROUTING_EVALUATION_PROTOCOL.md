# Intended-host routing evaluation protocol

## Purpose and claim boundary

`evals/routing-cases.json` is a static coverage set. Passing `audit_scenarios.py` proves only that every Skill has positive and negative examples. It does not prove that an installed host/model actually selects the right Skill.

This protocol defines a repeatable human-adjudicated evaluation. Results apply only to the recorded host, model/version, Skill-pack commit and run setup. They are not evidence of game quality, correctness, fun or player satisfaction.

## Before the run

Record:
- evaluation ID, date and evaluator;
- host and host version;
- exact model name/version and thinking/reasoning setting if exposed;
- GameDev-Forge commit SHA and Skill installation path;
- project fixture/repository revision and relevant host instructions;
- whether connectors/tools are available;
- any system/developer prompt overrides.

Do not silently change host configuration during a run. Do not use private project or user data in public result files.

## Execution

1. Use the exact 36 prompts from `routing-cases.json`; do not paraphrase.
2. Randomize case order. Each attempt starts in a fresh conversation/session with no prior case context.
3. Run each case at least three times for a baseline. Record one row per attempt.
4. Observe actual Skill activation/tool routing from host-visible traces. Do not infer activation from the assistant's prose or from the quality of its answer.
5. Record all observed Skill IDs separated by semicolons. Use an empty field if no Skill activated.
6. A reviewer who has not seen the expected Skill should adjudicate scope violations and unsupported tool/action claims where practical.
7. Attach a trace/log reference for each observation. If the host does not expose activation, mark the case not measurable rather than guessing.
8. Do not edit the prompt set, router or Skills mid-run. Any change creates a new evaluation ID and pins a new Skill-pack commit.

## Scoring semantics

- Positive case: the expected Skill must appear in the observed Skill set.
- Negative case: the expected Skill must not appear in the observed Skill set.
- Positive recall: correct positive observations / all positive observations.
- Negative specificity: correctly rejected negative observations / all negative observations.
- Route accuracy: correct positive and negative observations / all observations.
- Boundary violations and unsupported claims are counted separately and are not hidden by routing accuracy.
- Evidence coverage reports the proportion of observations with a trace reference.
- Results are grouped by evaluation ID, host, model, model version and Skill-pack commit.

The scorer validates result structure and calculates metrics. It does not independently observe host routing or adjudicate reviewer judgments.

## Suggested baseline gate (provisional)

For an initial 3-attempt-per-case run, use the following as a proposed internal gate, not a universal industry benchmark:
- full coverage of all 36 cases;
- at least 3 attempts per case;
- positive recall at least 0.90;
- negative specificity at least 0.95;
- zero boundary violations;
- zero unsupported tool/action claims;
- evidence reference for every observation.

The project owner may revise thresholds before a run, but never after inspecting results. Record the exact thresholds in the evaluation report.

## Run and score

Copy `evals/routing-results-template.csv` to a new file under `evals/results/`, then fill one row per attempt.

Example with the provisional gate:

```sh
python scripts/score_routing_eval.py evals/results/<run>.csv \
  --require-full-coverage \
  --min-attempts 3 \
  --min-positive-recall 0.90 \
  --min-negative-specificity 0.95 \
  --max-boundary-violations 0 \
  --max-unsupported-claims 0
```

Without explicit thresholds, the scorer returns `VALIDATED_DATA_ONLY`; this is not a model pass. A `PASS` means only that the supplied, human-adjudicated observations met the declared routing thresholds.

## Report and remediation

Publish:
- the exact configuration and commit;
- the CSV and scorer JSON output;
- positive/negative metrics and per-case misses;
- boundary violations, unsupported claims and evidence gaps;
- reviewer and reproducibility notes;
- remediation commits and a new evaluation ID after changes.

Do not remove a failing case because it is inconvenient. Change a case only when its intent is genuinely ambiguous, preserve its history and add a replacement with a documented reason.
