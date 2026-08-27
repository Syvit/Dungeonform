# Changelog maintenance

Dungeonform keeps a single source of truth for release notes at the repository root.

## Root changelog

- **Canonical file:** [`CHANGELOG.md`](../../CHANGELOG.md)
- Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- Versioning: [Semantic Versioning](https://semver.org/) (see also root [`VERSION`](../../VERSION))

When you change user-visible behavior, schemas, or public docs, add a bullet under the appropriate subsection of **`[Unreleased]`** (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`).

## Release process (planned)

1. Move `[Unreleased]` items into a new version section dated for the release.
2. Bump `VERSION` and add a git tag (e.g. `v0.1.0`).
3. Update compare/tag links at the bottom of `CHANGELOG.md`.
4. Optionally add a short per-release note in this folder (see below).

## Optional per-release notes

For long releases or research dumps that would clutter the root file, you may add:

```text
docs/changelog/YYYY-MM-DD-vX.Y.Z.md
```

Link that note from the corresponding section in `CHANGELOG.md`. Keep the root entry as the summary; put deep rationale, screenshots, or experiment logs in the optional note.

## What not to changelog

- Pure typo fixes in internal comments
- WIP branches that never merge
- Claims of a working Skyrim plugin until one actually ships
