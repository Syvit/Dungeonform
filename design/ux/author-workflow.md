# Author workflow

End-to-end flow for creating content that Dungeonform can consume. Tooling for each step is **planned**; this document defines the intended author experience.

## Pipeline summary

1. **Snapshot cell** — Capture or author a reusable dungeon cell piece in the Creation Kit (or equivalent).
2. **Define sockets** — Mark exits (N/E/S/W/Up/Down), tags, and size classes.
3. **Pack** — Write tile JSON + form ref map + navmesh placeholders into a tile pack.
4. **Generate** — Run the seeded generator with a dungeon request.
5. **SSEEdit / ESP** — Resolve refs and emit or patch a plugin for in-game use.

See also [generation-pipeline.md](../diagrams/generation-pipeline.md).

## 1. Snapshot cell

- Build a modular piece with clear doorways and a known footprint (grid units).
- Prefer kitbash-friendly bounds so rotation and abutment stay predictable.
- Note editor IDs for statics, markers, and any spawn anchors.

## 2. Define sockets

- One socket per connectable opening.
- Record direction in tile-local space; generator applies rotation.
- Assign `sizeClass` and tags consistent with the rest of the pack ([socket-system.md](../generator/socket-system.md)).
- Mark required exits that must not remain open.

## 3. Pack

- Add `tiles/*.json` matching `schemas/tile.schema.json`.
- Fill `refs` with logical keys; map them in `refs/forms.json`.
- Add navmesh/portal placeholders under `navmesh/`.
- Update `pack.json` manifest and theme tags.

Validate JSON against schemas when tools exist; until then, hand-check against examples under `examples/tiles/`.

## 4. Generate

- Author a request JSON (`schemas/dungeon-request.schema.json`): seed, size, theme, required rooms, constraints.
- Run the generator (CLI/UI TBD) against one or more packs.
- Inspect diagnostics: connectivity, backtracks, unmet requirements.
- Iterate on pack sockets or request constraints if generation fails.

## 5. SSEEdit / ESP

- Take the layout instance list and resolve logical refs to forms.
- Place cell references / world data via SSEEdit scripts or future exporters.
- Test in-game; do **not** treat scaffold docs as a working plugin.

## Feedback loop

Failed generations should point authors at:

- Stuck sockets (size/tag mismatch)
- Missing required room types in the pack
- Size budget too small for constraints

Update design docs when real CK/SSEEdit friction appears.
