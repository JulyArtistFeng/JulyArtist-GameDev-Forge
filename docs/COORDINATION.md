# Scoped game-development handoffs

Use this with trusted workers on a local Git project. Separate folders prevent accidental shared edits. They are not OS access controls. The host must separately enforce context and filesystem isolation before delegating. Until then, use a single coordinator or deterministic build jobs. Never give an untrusted process unrestricted shell access.

## Run a batch

Start with a clean project root and a new session path outside the repository. Keep the approved order outside both directories. Replace BASE with the full output of git rev-parse HEAD. For example, the following two workers each get the approved game brief and a different existing source file.

```json
{
  "base": "BASE",
  "workers": {
    "gameplay": {"read":["examples/tideway.json"],"write":["recipes/tideway/game.html"]},
    "testing": {"read":["examples/tideway.json"],"write":["scripts/test_tideway.cjs"]}
  }
}
```

```sh
python scripts/coordinate.py prepare . ../order.json ../session
# Give each worker only their approved task and workers/<role> folder.
# Wait for all writers to stop before collecting.
python scripts/coordinate.py collect . ../order.json ../session
python scripts/coordinate.py verify . ../order.json ../session
```

Each write path requires changed, nonempty bytes. New files are allowed. Deletion, symlinks, permissions, hidden paths and arbitrary file names are outside this adapter. All inputs are regular Git blobs at the recorded commit. Limit the list to the necessary files. A reader of another worker's output sees the old bytes. Run dependent work in a subsequent batch.

Keep the original order and receipt under coordinator control. Only use the review directory after a successful collect and verify. For an independent check, give a fresh reviewer only that snapshot, acceptance criteria and relevant runtime artifacts. Keep their decision outside the snapshot. Verify again after review. Record the candidate digest with every finding. Never accept a modified snapshot. In case of failure keep diagnostics and start a new session directory.

The review snapshot is the union of declared paths, not a full checkout. The coordinator still needs to apply accepted changes in a clean integration checkout, test the integrated build, and compare it with the approved bytes. This tool never commits or publishes. A successful verification does not change review status.

## CI exercise

The browser job runs scripts/coordination_trial.py after playing both games. Three paired trials alternate order between serial and parallel scheduling of the same two Python builders from a clean temporary checkout. Every attempt repeats preparation, collection and verification. The report includes elapsed time, observed subprocess invocation overlap and file digests. The job rejects differences across trials or from the files used by Chromium. Inspect test-results/coordination in the diagnostics. The times include local Git and process overhead. This exercise cannot measure developer skill, reviewer independence or quality improvement from adding agents.
