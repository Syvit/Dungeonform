# Algorithms: navmesh stitching

Research questions for merging **per-tile nav quads** into a cell-ready navmesh across block exits. Mundusform baseline: each block lists centered quads; `MarkTile` unions them; export writes SSEEdit script; CK requires a small navmesh edit+save after import.

---

## Mundusform baseline (facts)

From wiki + `NavmeshTool.h` / `RiftManager.cpp`:

- Nav data per block: list of `[x, y, z, quadsize]`; position = **tile center**.
- On place: `MarkTile(x,y,z,quadsize)` accumulates into a map (`TileMap` size comments: 4096 / height 256 — verify semantics in `.cpp`).
- Suggested: **one quad size per tileset**; mixed sizes may fail to connect.
- Export path: `ExportNavmesh` / `ExportNavmeshChunk` + Papyrus `Mundusform_ExportNavMesh`.
- Player tool: walk-path quad laying as alternate authoring.

`[UNKNOWN]` Exact neighbor linking rules when two quads share an edge vs only corner-touch.  
`[UNKNOWN]` How Z mismatches at exits are handled (ramps: separate up/down blocks exist).

---

## Problem statement

Given placed blocks \(B_i\) with local nav fragments \(N_i\) and exit sockets \(E_{ij}\), produce a single navmesh \(N\) such that:

1. Agents can path from entrance to exit (and preferred side rooms).
2. No huge gaps at socket interfaces.
3. Triangle/vert counts stay within workable CK/engine limits.
4. Export format matches what xEdit/CK expect for interior cells.

---

## Research questions

### RQ-N1 — Interface contract

What must two adjacent tiles guarantee at a shared exit for automatic stitch?

- Matching quad size?
- Coplanar Z within ε?
- Overlapping or abutting centers along the exit normal?
- Explicit “portal edge” IDs in JSON (Mundusform does **not** have this today)?

**Hypothesis:** Explicit portal edges beat hoping quads meet. `[SPECULATION]`

### RQ-N2 — Stitch strategies

| Strategy | Description | Risks |
|----------|-------------|-------|
| A. Union + flood adjacency | Mundusform-like mark occupied quads; link neighbors | Gaps if misaligned |
| B. Portal weld | At each exit, insert shared verts/edge between left/right tile meshes | Needs precise socket frames |
| C. Strip bridge | Always generate a thin corridor nav strip between exits | Extra tris; visual mismatch if geometry differs |
| D. Regen whole cell | Ignore per-tile nav; rebuild from collision/heightfield offline | Hard; Skyrim format mapping `[UNKNOWN]` |
| E. CK finalize only | Export geometry only; hand/auto nav in CK | Fails “fully procedural” |

**Prefer:** A improved with validation → B for failure cases. Keep E as escape hatch.

### RQ-N3 — Verticality

- Ramps/stairs: should nav be stepped quads or sloped triangles?
- Mundusform stores integer Z on tiles — precision enough?
- Multi-level overlaps in XY: AABB is 2D — nav can collide floors. `[MEASURE]`

### RQ-N4 — Export fidelity

- Does xEdit script create full `NAVM` / `NVPP` (or SE equivalents) that path correctly without CK?
- Why does wiki require CK navmesh save? (finalize flags, spatial index, cover data?) `[UNKNOWN]` — critical for headless bake.

### RQ-N5 — Validation oracles

Automated checks before export:

- Connectivity: BFS on dual graph of nav tris/quads from entrance seed.
- Clearance: optional agent radius.
- Orphan components count.
- Max edge length / spike verts after rotation.

### RQ-N6 — Performance budgets

- Soft caps for quad count, tri count, vert count per cell.
- Correlation with load hitch / SKSE PlaceAtMe time during gen. `[MEASURE]`

### RQ-N7 — SkyMP / runtime

If nav is baked into ESP, runtime stitch may be unnecessary. If runtime rifts rebuild nav, does multiplayer need shared nav hashes? See `constraints/skymp.md`.

---

## Proposed experiment ladder

1. **Static two-tile join** — hall + hall at 0°; assert nav connectivity; record gap metrics.
2. **Bearing join** — 90° corner; verify rotation of quads matches forms.
3. **Ramp join** — up/down pair; pathing test in-game.
4. **Mixed quad sizes** — document failure modes (wiki warning).
5. **CK-less load** — import `.pas` only; test if pathing works without CK touch (answers RQ-N4).

Log under `experiments/` with IDs `EXP-01x` when started.

---

## Interim guidance for layout engine

Until stitch is hardened:

- Enforce **single nav quad size** per tileset.
- Author nav so exit-adjacent quads sit on a shared lattice (e.g. 128).
- Treat missing connectivity after gen as **hard failure** (retry/backtrack), not silent export.
- Keep CK finalize in the documented pipeline until RQ-N4 is closed.

---

## Glossary

| Term | Meaning |
|------|---------|
| Quad / tile | Axis-aligned nav square marked by center + size |
| Stitch | Creating traversable adjacency across block boundary |
| Portal | Explicit exit frame used for welding nav |
| Bake | Writing nav into ESP via xEdit/CK |
