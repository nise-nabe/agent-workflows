---
name: github-release
description: >-
  Generic workflow for preparing a versioned release, publishing a build artifact
  as a GitHub Release asset, and updating any downstream registry or index. Use
  when a repository has a manual release process and the user asks to cut or
  publish a release.
---

# GitHub release asset workflow

Use this as the generic orchestration layer. Always read the repository's local
release skill or release documentation first; it owns version files, changelog
format, build commands, artifact names, tag conventions, and whether releases are
stable or prereleases.

## 1. Establish the release contract

Before editing, identify:

| Field | Examples |
|-------|----------|
| Version source | `gradle.properties`, `build.gradle.kts`, `package.json` |
| Changelog | `CHANGELOG.md`, release notes file, GitHub-generated notes |
| Verification gate | targeted tests, full build, packaging task |
| Artifact | ZIP, JAR, installer, binary, container image reference |
| Tag format | `v1.2.3`, `1.2.3`, `release/1.2.3` |
| Release channel | stable, prerelease, draft |
| Downstream index | plugin registry, package repository, installer metadata |

If any of these are unclear and materially change the release, ask before tagging.
Do not guess signing, Marketplace publishing, or registry automation that the
repository does not configure.

## 2. Prepare the release commit

On a release branch from current `main`:

1. Bump the version in the canonical version source.
2. Move or write release notes for exactly that version.
3. Leave the changelog ready for the next development cycle when the project uses
   an unreleased section.
4. Commit only release-related files.

Keep feature work out of the release preparation commit.

## 3. Verify before tagging

Run the repository's release verification gate, then build the artifact. Inspect
the artifact metadata when possible: version, artifact name, compatible runtime
or platform, and embedded changelog. Do not tag from an unverified working tree.

## 4. Land the release commit

Open the release-preparation PR unless the repository explicitly uses direct
release pushes. Merge only with the user's explicit approval or repository
automation that already permits it. Pull `main` after merge.

## 5. Tag the merged commit

Tag the merged `main` commit, not an unmerged branch commit:

```bash
git tag v<version> <main-merge-commit>
git push origin v<version>
```

Use the repository's actual tag format if it is not `v<version>`.

## 6. Publish the GitHub Release asset

Typical form:

```bash
gh release create v<version> <artifact-path> \
  --repo <owner>/<repo> \
  --title v<version> \
  --notes-file <notes-file>
```

Add `--prerelease` only when that is the repository's channel convention. After
creation, verify the release page and asset download URL. Record the exact asset
URL for downstream registry updates.

## 7. Update downstream registries or indexes

If the project is consumed through a registry, package index, installer manifest,
or custom repository, update it after the asset exists:

1. Update the canonical registry source.
2. Regenerate derived index files.
3. Run the registry validator.
4. Commit source and regenerated files together when the repository requires it.
5. Deploy or merge the registry change, then verify the public index URL.

## 8. Final response

Report the release URL, asset URL, downstream registry URL, verification results,
and anything intentionally not published (for example Marketplace, signing, or a
missing downstream channel).
