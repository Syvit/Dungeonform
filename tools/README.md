# tools/

Scripts and helpers for Dungeonform development. **None are implemented yet** (scaffold phase).

## Planned tooling

| Tool / script | Purpose |
|---------------|---------|
| Schema validation | Check `examples/` (and fixtures) against `schemas/` |
| Doc generation | Derive tables or reference snippets from schemas |
| Changelog helpers | Optional checks that Unreleased notes accompany schema/API changes |
| Vendor helpers | Submodule/subtree sync docs or pin verification |

## Conventions (when scripts land)

- Prefer portable scripts (Node, Python, or shell) documented in this folder.
- Keep CI-friendly: non-interactive, clear exit codes, runnable from repo root.
- Document invocation in the script header and link from [`validate-examples.md`](validate-examples.md) where relevant.

See [`validate-examples.md`](validate-examples.md) for the planned examples-validation workflow.
