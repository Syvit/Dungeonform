# Contributing to Dungeonform

Thanks for helping build a Mundusform-based tool for fully procedural Skyrim tile dungeons.

This repository is early: **documentation, schemas, and design come first**. There is no working Skyrim plugin in the scaffold. Please do not open PRs that claim a finished generator or ESP exporter unless the code actually does that.

## Where work is tracked

Before starting a non-trivial contribution, check:

1. [`docs/management/STATUS.md`](docs/management/STATUS.md) — current phase / milestone  
2. [`docs/management/TODO.md`](docs/management/TODO.md) — active tasks  
3. [`docs/management/GOALPOSTS.md`](docs/management/GOALPOSTS.md) — pass/fail targets your work should advance  

PRs should name the **goalpost** (`GP-x.y`) or backlog id (`BL-xx`) they serve. See also the PR checklist in [`docs/management/CHECKLISTS.md`](docs/management/CHECKLISTS.md) and [definition of done](docs/management/DEFINITION-OF-DONE.md).

## Ways to contribute

### Docs and design

- Improve clarity in `design/`, `docs/`, and examples.
- Keep diagrams in `design/diagrams/` in sync with prose.
- When you change public behavior or schemas, update root [`CHANGELOG.md`](CHANGELOG.md) under `[Unreleased]` (see [`docs/changelog/README.md`](docs/changelog/README.md)).

### Research

- Notes on Creation Kit modular cells, navmesh portals, SSEEdit scripting, and Mundusform parallels are welcome.
- Prefer linking sources; avoid pasting large third-party materials.

### Code (once ported)

- Match existing style when code lands; keep changes focused.
- Validate tile / request JSON against `schemas/` when a validator exists.
- Do not commit build outputs, `.esp` binaries, or secrets (see [`.gitignore`](.gitignore)).

## Pull requests

1. Fork / branch from the default branch.
2. Keep PRs small and described (what + why).
3. Update changelog bullets for user-visible or schema changes.
4. Do not force-push shared branches unless maintainers ask.

## Upstream attribution

Dungeonform builds on ideas from [Mundusform](https://github.com/hefftv/Mundusform) (MIT, © Bryn Stringer 2020). Preserve license attribution when porting or adapting Mundusform material. See [`LICENSE`](LICENSE).

## Conduct

Be respectful in issues and reviews. Assume good intent; prefer concrete, actionable feedback.

## Questions

Open an issue for design questions or ambiguities in schemas before large implementation PRs.
