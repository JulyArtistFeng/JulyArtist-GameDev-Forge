# Godot adapter runtime validation

The first executable adapter fixture is pinned to the official Godot 4.7.2 stable official editor build. Linux x86_64 and Windows x86_64 binaries are downloaded from the official Godot GitHub release and verified against their GitHub release asset SHA-256 digests before execution.

**Fixture runtime result:** PASS on Ubuntu and Windows runners in [workflow run #4](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge/actions/runs/49549347054), bound to commit `e8d4b6128680e8e245f2f719c39155d3c45d79ff`.

The opt-in/paths-filtered workflow `.github/workflows/godot-adapter.yml` verifies:

1. exact editor version/build identity;
2. resource import on a clean fixture;
3. headless main-scene startup and a required output marker;
4. a project-owned `SceneTree` script and its required output marker;
5. negative preflight behavior for a directory without `project.godot`.

A passing fixture run verifies the documented command sequence for that exact editor build on the tested Ubuntu and Windows runners. It does not verify the user's full game project, Windows/macOS, C#/.NET, visual/audio quality, input, export templates, target devices, performance or release readiness. Do not promote those dimensions to PASS based on this workflow.

The fixture uses the same Godot 4.7 feature hint pattern found in a current project. That hint is not an exact engine version; the binary's `--version` output is the version authority.
