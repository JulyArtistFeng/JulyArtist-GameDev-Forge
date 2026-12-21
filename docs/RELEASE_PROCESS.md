# Explicit release process

## Principle

A green CI run means the tested checks passed for one exact commit. It is not permission to publish. The quality workflow is verification-only: it must not create tags, GitHub Releases, upload binaries, publish packages or deploy a public demo.

## Preconditions

Before any release, a maintainer must explicitly initiate the release and verify:

1. The intended branch and exact commit SHA are identified; the branch has not moved since validation.
2. Required CI checks passed for that exact SHA. A later commit requires a new run.
3. The release scope, version, changelog and known limitations are reviewed.
4. The repository license decision is explicit. All bundled assets, fonts, music, code and dependencies have recorded provenance and compatible rights.
5. Secret scanning, dependency review, artifact hashes and clean-checkout installation/launch checks are complete.
6. Store, platform, privacy, age-rating and disclosure requirements are addressed where applicable.
7. The release artifact, source revision, build environment and rollback/revocation plan are recorded.

## Manual procedure

- Review the release candidate and its evidence.
- Build from a clean checkout of the exact validated commit.
- Verify the artifact and record SHA-256 hashes.
- Have the maintainer initiate publication deliberately. For this repository, create a **new** branch named `release-request/vX.Y.Z-alpha-<12-char-validated-main-sha>` from the exact validated `main` commit. The dedicated release-request workflow checks that the branch was newly created by the repository owner, the embedded SHA matches current `main`, VERSION/package/root Skill metadata agree, and the exact commit has a successful `quality` run before creating a prerelease. This is the explicit release action; ordinary pushes to `main` never publish.
- Confirm the published tag points to the validated commit. This source-only alpha release has no uploaded binary artifacts; if artifacts are added later, verify their hashes against the recorded build.
- Record the release URL, timestamp, commit, artifact hashes and any follow-up issue.

## Forbidden shortcuts

- Do not publish because a commit message contains a release-looking phrase.
- Do not automatically publish from a normal push or pull-request merge.
- Do not move or overwrite an existing release tag to make it match a new build.
- Do not treat CI success, a showcase folder or an edited trailer as a public playable demo.
- Do not upload private project data or user assets to third-party services without authorization.

## Rollback

If a release is defective, stop further distribution, preserve the original tag/artifact for audit, publish a clear notice, and use the platform's supported withdrawal or replacement procedure. Do not rewrite history or silently replace an artifact under the same version.
