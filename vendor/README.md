# vendor/

Future home for **Mundusform** (and related) source used by Dungeonform.

## Current status

**Nothing is vendored yet.** Do not clone the full [Mundusform](https://github.com/hefftv/Mundusform) tree into this directory unless the maintainers explicitly request it — the upstream repo is large, and this project is still in scaffold / early design.

## Recommended approaches (when ready)

Prefer one of:

### Git submodule

```bash
git submodule add https://github.com/hefftv/Mundusform.git vendor/Mundusform
git submodule update --init --recursive
```

Pin a known-good commit; document the pin in `THIRD_PARTY.md` and `CHANGELOG.md` (Unreleased).

### Git subtree

Useful if you want Mundusform history merged into this repo without submodule workflow:

```bash
git remote add mundusform https://github.com/hefftv/Mundusform.git
git fetch mundusform
git subtree add --prefix=vendor/Mundusform mundusform main --squash
```

Update later with `git subtree pull` as needed.

## Guidelines

- Record license and attribution in [`THIRD_PARTY.md`](../THIRD_PARTY.md).
- Prefer extending Mundusform patterns over forking large unrelated copies.
- Agents: **do not** vendor Mundusform automatically as part of routine scaffolding.
