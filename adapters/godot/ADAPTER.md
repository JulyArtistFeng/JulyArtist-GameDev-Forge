# Godot adapter

**Status:** documented and structurally audited; **not runtime-verified yet**. A pinned Godot 4.7.2 Linux fixture workflow is provided in `.github/workflows/godot-adapter.yml`; its runtime result must be checked before claiming fixture verification. Full-project and device validation are separate.

## Trigger and non-triggers

Use this adapter only when the target repository contains a Godot project (normally `project.godot`) and the installed Godot executable has been identified. It supports project audit, import/parse smoke, headless startup smoke, integration with the project's existing test framework, and export preparation.

Do not use it for Unity, Unreal, a generic folder containing `.gd` files without a project marker, or a Godot migration unless the user explicitly approves that migration. Do not assume Godot 4, a particular renderer, GDScript, C#, export template, platform or test plugin.

## Required inputs

- Exact project root and clean/dirty working-tree state.
- `project.godot` and any project-local `AGENTS.md`, README or build/test instructions.
- Project-pinned editor version, if any; installed editor executable and its `--version` output.
- Target platform/export preset only when export is in scope.
- Existing test framework/plugin and its project-pinned version, if present.

If the editor version cannot be confirmed or conflicts with the project's pinned version, stop before version-sensitive commands and report `BLOCKED` or `CONFLICT`.

## Detection and baseline

1. Confirm `project.godot` exists at the selected project root. Do not infer Godot from file extensions alone.
2. Read `config/features`, project settings, CI workflows, docs and lockfiles for compatibility clues. These are clues, not a substitute for the installed executable's version.
3. Run `<godot-binary> --version` and `<godot-binary> --help`; retain the output. On macOS the executable may be inside the application bundle.
4. Check whether the project uses GDScript, C#, GDExtension or third-party plugins. Inspect plugin manifests and the repository's existing CI commands before choosing a test path.
5. Record the baseline commit, dirty files, `.godot/` cache state, project entry scene and target export preset.

## Safe command patterns

Replace placeholders with verified paths and values. Use the exact binary found during the audit; do not assume the executable is named `godot` on every platform.

### Import resources in a disposable checkout

```sh
<godot-binary> --headless --path <project-root> --import
```

This uses the editor to import resources and quit. It can create or update `.godot/` cache data, so prefer a clean disposable worktree and do not discard user-generated data.

### Headless startup smoke

```sh
<godot-binary> --headless --path <project-root> --quit-after 120
```

This can expose startup and script/resource errors during the selected frame window. It does not validate rendering, visual quality, audio output, input feel, GPU compatibility or device lifecycle.

### Run a project-owned SceneTree/MainLoop harness

```sh
<godot-binary> --headless --path <project-root> --script res://<project-test-script>.gd
```

Use only a script that is designed to run as a `SceneTree` or `MainLoop`, and confirm the exact script contract in the installed-version docs. Prefer the project's existing test framework/plugin; its invocation and report parser are version-specific and must be read from the project lockfile and plugin documentation. Do not pretend the engine's optional `--test` switch is a general project test runner; the official CLI reference notes it requires an engine compiled with `tests=yes`.

### Build C# solutions (only for a C# project)

```sh
<godot-binary> --headless --path <project-root> --editor --build-solutions --quit
```

Confirm the installed Godot build includes the required .NET support and that the project's .NET SDK/runtime is installed. A successful editor build is not a substitute for gameplay tests.

### Export (only when the preset and templates are present)

```sh
<godot-binary> --headless --path <project-root> --export-release "<export-preset-name>" "<output-path>"
```

The preset must match `export_presets.cfg`; required export templates must be installed. Do not invent a preset or claim export success because the command was prepared. The output directory must exist where required by the installed version.

## Verification sequence

1. Re-run version and help checks in the same environment used for the test.
2. Import in a clean checkout; inspect exit code and complete log for parse/import errors.
3. Run the project's own unit/integration tests. If no test framework exists, report the gap and propose a small project-native harness; do not silently add a third-party plugin.
4. Run the headless startup smoke and inspect the log, not just the exit code.
5. For player-facing work, run a rendered build and capture the actual scene/route. Headless success cannot satisfy visual/audio/input acceptance.
6. Export only the approved platform/preset. Install and launch on the named target when device validation is required.
7. Capture source commit, exact editor version, commands, exit codes, log paths, test report paths, output hashes and unassessed dimensions.

## Negative tests and fail-closed behavior

- A selected root without `project.godot` is not a Godot project; do not execute Godot against a guessed parent folder.
- A missing editor binary is `BLOCKED`, not a successful skipped check.
- A project-pinned version that conflicts with the installed editor is `CONFLICT`; do not auto-upgrade or migrate.
- An unknown export preset, missing export template, failed import or failed test report is `FAIL`/`BLOCKED` as appropriate.
- A zero exit code with an empty, missing or stale test report is not sufficient evidence of a test pass.

## Evidence record

At minimum record: project path, baseline commit, working-tree state, Godot version/build flavor, OS, command and working directory, exit code, stdout/stderr/log path, test framework/version, report path, export preset/platform, artifact SHA-256, and dimensions not assessed.

## Official references

- [Godot command line tutorial (latest)](https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html)
- [Godot command line tutorial (stable)](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html)

The `latest` documentation is a discovery aid. Before running a command, confirm it exists in the exact installed version's `--help` output and version-matched documentation. Official docs note that unknown command-line arguments may have no effect, so do not infer support from a silent invocation.
