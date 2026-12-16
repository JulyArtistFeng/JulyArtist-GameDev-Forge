---
name: build-release
description: "Creates and verifies reproducible game builds, packages and release candidates for the project's declared platforms. Use for export failures, packaging, installers, build pipelines, upgrade tests or release preparation. Not for publishing to stores or deploying externally without explicit authorization."
---

# Build and release preparation

## Procedure

Keep design-only boards, fixtures and private reference art outside the player package. Relate [visual reviews](../../docs/VISUAL_TARGETS.md) to this build and test the installed route again.

1. Read project build instructions and detect the actual engine/toolchain version, dependency locks, target platforms, signing requirements and output layout.
2. Record the source commit, working-tree diff, configuration, environment, build command and required inputs. Preserve local changes.
3. Build from a clean or explicitly documented workspace. Do not claim reproducibility if undeclared local state is required.
4. Capture build logs, exit code, warnings, package identity, version, size and SHA-256 of each deliverable. Verify that the package corresponds to the source revision reported.
5. Install/launch the produced artifact where possible. Exercise the required player journey, input, save/reload, upgrade/migration and platform lifecycle relevant to the release.
6. Verify assets, fonts, audio, licenses, configuration, signing and platform-specific requirements. Do not include secrets, credentials or private keys in the package.
7. Compare against the previous approved release for compatibility and regressions. Preserve rollback and migration paths.
8. Prepare release notes, known limitations, installation steps and evidence. Publishing, store submission, deployment or external account actions require explicit user authorization.

## Status vocabulary

`built` means an artifact was produced. `installed` means it was installed on a named target. `smoke-tested` means the selected startup checks ran. `journey-verified` means the named player path ran. `released` means the user authorized and completed the external publication. Never use one status as a substitute for another.
