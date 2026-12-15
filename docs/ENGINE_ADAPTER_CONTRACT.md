# Engine adapter contract

## Purpose

Adapters provide optional, version-aware instructions for a detected engine. They do not change the engine-neutral core or make an engine a required dependency.

## Required adapter record

Each adapter directory must contain:

- `adapter.json` using `gamedev-engine-adapter/1`;
- `ADAPTER.md` with detection, version policy, safe commands, test/build guidance, evidence requirements, limitations and official references.

The manifest must identify project markers, a version policy, capability status, official documentation and whether runtime validation has actually been performed. `runtime_verified: false` is the default. An adapter must never claim runtime verification from a documentation review or a static test.

## Detection and version rules

1. Detect from project files (for example, `project.godot`, `ProjectSettings/ProjectVersion.txt`, or a `.uproject` file), not from user history or repository name. Use `scripts/probe_project.py` as a conservative marker probe when available; it does not establish the installed engine version.
2. Confirm the installed executable and exact version using its own version output.
3. Compare project-pinned, CI-pinned and installed versions. Report conflicts; do not pick one silently.
4. Read the official documentation matching the installed version. A current/latest URL is a starting point, not proof that an older project supports the same flags or APIs.
5. Do not download, install, upgrade or migrate an engine without explicit authorization.

## Command execution rules

- Prefer the project's existing scripts, CI commands and test framework.
- Use clean workspaces for import/build operations that generate caches or mutate project metadata.
- Do not pass secrets in command-line arguments or store them in logs.
- Capture exact command, working directory, engine version, environment, exit code, stdout/stderr, generated paths and SHA-256 hashes.
- Treat timeouts, missing tools, skipped tests, empty reports and partial exports as BLOCKED/FAIL, not PASS.
- Distinguish headless startup from rendered runtime, audio/input review, target-device testing and human playtesting.

## Adapter validation gates

- **Static:** manifest schema, required sections, official references, project markers and honest runtime status.
- **Clean checkout:** run the documented baseline procedure against a disposable fixture/project at the pinned version.
- **Negative:** deliberately use a missing/invalid project marker, unsupported version or invalid test/build target; the adapter must fail closed with a useful reason.
- **Evidence:** bind results to exact source revision, tool version and generated artifact hashes.

An adapter remains `documented_not_runtime_verified` until clean-checkout and negative runtime tests pass on a named engine version and operating environment. Static audit success does not promote that status.
