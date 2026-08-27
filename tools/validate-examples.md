# Planned workflow: validate examples against schemas

**Status:** Design-only — no validator script exists yet.

## Goal

Ensure every file under `examples/` conforms to the corresponding contract in `schemas/`, so fixtures stay trustworthy as the dungeon layout model evolves.

## Intended flow

1. **Author or update a schema** under `schemas/` (e.g. tile definition, dungeon graph, placement constraints).
2. **Add or update examples** under `examples/` that exercise happy paths and important edge cases.
3. **Run the validator** (future CLI under `tools/`), for example:

   ```text
   # Illustrative — command name TBD once tooling exists
   tools/validate-examples
   # or: npm run validate:examples / python -m tools.validate_examples
   ```

4. **Fail CI on mismatch** — validation should exit non-zero if any example fails schema checks, unknown `$ref`s, or undeclared required fields.
5. **Update CHANGELOG** under **Unreleased** when schemas or example contracts change in a user-visible way.

## Expected checks (when implemented)

- JSON (or chosen format) parses successfully
- Instance validates against the declared schema ID / path mapping
- Optional: cross-file consistency (e.g. tile IDs referenced by a layout exist in a tile catalog example)
- Clear error output with file path and schema path

## Mapping convention (proposed)

Document the concrete mapping in schema READMEs when they exist. A likely convention:

| Examples path | Schema path |
|---------------|-------------|
| `examples/<area>/*.json` | `schemas/<area>/*.schema.json` |

Exact filenames and `$id` URIs will be defined with the first real schemas.

## Until tooling exists

- Manually review examples against schemas when either changes.
- Prefer small, readable fixtures over large dumps.
- Mark incomplete or speculative examples clearly in their own headers or sibling README notes.
