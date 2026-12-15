# Godot adapter runtime validation

The first executable adapter fixture is pinned to the official Godot 4.7.2 stable Linux x86_64 editor build. The binary is downloaded from the official Godot GitHub release and verified against the release asset SHA-256 before execution.

The opt-in/paths-filtered workflow `.github/workflows/godot-adapter.yml` verifies:

1. exact editor version/build identity;
2. resource import on a clean fixture;
3. headless main-scene startup and a required output marker;
4. a project-owned `SceneTree` script and its required output marker;
5. negative preflight behavior for a directory without `project.godot`.

A passing fixture run verifies the documented command sequence for that exact editor build and Linux runner only. It does not verify the user's full game project, Windows/macOS, C#/.NET, visual/audio quality, input, export templates, target devices, performance or release readiness. Do not promote those dimensions to PASS based on this workflow.

The fixture uses the same Godot 4.7 feature hint pattern found in a current project. That hint is not an exact engine version; the binary's `--version` output is the version authority.
