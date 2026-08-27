# Generation pipeline

Status: mixes **inherited Mundusform stages** with **planned Dungeonform stages**. Treat the numbered pipeline as the target end-to-end flow; call out where today’s `BuildRift` short-circuits it.

## Pipeline at a glance

```text
 seed + profile + library
           │
           ▼
  ┌────────────────────┐
  │ 1. Resolve inputs  │  validate library, tileset, budgets
  └─────────┬──────────┘
            ▼
  ┌────────────────────┐
  │ 2. Layout graph    │  planned: rooms/corridors or WFC
  │    (or rift walk)  │  inherited: entrance→hall→room→…
  └─────────┬──────────┘
            ▼
  ┌────────────────────┐
  │ 3. Tile placement  │  pick Block, rotate Z, place forms
  └─────────┬──────────┘
            ▼
  ┌────────────────────┐
  │ 4. Constraint fix  │  close exits, reject overlaps, retry
  └─────────┬──────────┘
            ▼
  ┌────────────────────┐
  │ 5. Navmesh merge   │  stitch TileLists across blocks
  └─────────┬──────────┘
            ▼
  ┌────────────────────┐
  │ 6. Emit            │  spawn in cell and/or SSEEdit .pas
  └────────────────────┘
```

---

## Stage 0 — Trigger

**Inherited:** player uses Mundusform toolbench / pillar near Whiterun, or Papyrus/native calls `BuildRift` with a target `TESObjectREFR`, cell, and worldspace.

**Planned:** `Dungeonform.SetSeed` + `BuildDungeon(profile)` (or equivalent) from a host quest/mod. Optional: headless/offline CLI later — not required for Phase 2.

Inputs:

| Input | Meaning |
| --- | --- |
| Seed | `uint32` / `uint64` — drives all RNG |
| Profile | Target size, tileset id, tag filters, room/hall budgets |
| Library | Loaded `BlockLibary` (or successor) |
| Anchor | Target ref / cell origin for placement |

---

## Stage 1 — Resolve inputs

1. Load and parse block JSON (see [json-schema.md](../api/json-schema.md)).  
2. Index blocks by `type`, entrance socket id, and **planned** tags.  
3. Verify minimum set: entrance, straight hall, room, exit (Mundusform requirement); `end` for capping.  
4. Fail fast if the profile requests a tileset with incomplete sockets.

---

## Stage 2 — Layout

### Inherited (rift walk)

Approximate Mundusform wiki behavior:

1. Place **entrance**.  
2. Grow with **hall** pieces.  
3. Place **room**.  
4. Continue **hall** toward **exit**.  
5. Cap remaining open exits with **end** tiles.  

Selection is constrained by exit entrance-type matching and bounding-box free space. This is procedural decoration of a mostly fixed story, not a full spatial search.

### Planned (graph / constraint)

See [ADR 0002](../decisions/0002-tile-graph-generator.md) and [procedural-generation.md](../guides/procedural-generation.md).

1. Sample a **topology** from the seed: number of rooms, connectivity (tree vs loops), critical path length.  
2. Assign **sockets** (N/E/S/W or continuous bearings) that must be satisfied by hall/room tiles.  
3. Optionally run **WFC** or greedy backtracking over tile prototypes with adjacency rules.  
4. Emit an ordered list of **placement jobs**: `(blockId, worldX, worldY, worldZ, yawDegrees)`.

Determinism rule: no wall-clock or pointer-ordered iteration without a seed-stable sort.

---

## Stage 3 — Tile placement

For each placement job:

1. Deep-copy the `Block` (forms, navlist, exitslist, bounding box).  
2. **Rotate around pivot** on Z only (`Block::RotateAroundPivot`) so the block’s entrance aligns with the parent exit bearing.  
3. Translate so entrance meets the open exit.  
4. Spawn / record each `FormRef` (plugin name + decimal form id + transform + scale%).  
5. Transform nav tiles and child exits into world space.

Authoring invariant (inherited guidelines): blocks are authored with hall/entrance at `(0,0,0)`, facing +Y; the engine owns rotation.

---

## Stage 4 — Constraint repair

1. **Overlap:** reject if new `BoundingBox` intersects existing ones; backtrack or pick alternate block.  
2. **Open exits:** queue unmatched exits; prefer halls/rooms that satisfy socket type; else place `end`.  
3. **Budgets:** stop growing when room/hall counts or bounding world size hit profile limits.  
4. **Connectivity (planned):** ensure entrance reaches exit via BFS on the dual graph of placed tiles; repair or regenerate if not.

---

## Stage 5 — Navmesh merge

1. Collect all world-space nav tiles from placed blocks.  
2. Join neighboring quads that share edges within tolerance (same tile size strongly preferred).  
3. Produce a navmesh structure suitable for:  
   - runtime use in the staging cell, and/or  
   - SSEEdit script emission.  

**Inherited caveat:** mixed tile sizes may fail to connect; keep one size per tileset until a standard micro-tile pass exists.

---

## Stage 6 — Emit

### Runtime spawn (inherited + planned)

Place refs into the target cell relative to the anchor. Host mods may move the player, attach quest markers, or register enemies separately.

### SSEEdit export (inherited)

1. Write a `.pas` script (Mundusform: `UndauntedRift.pas` under Documents\\…\\SKSE\\).  
2. User copies to SSEEdit Edit Scripts, applies to a cell, saves ESP.  
3. Open in Creation Kit; make a small navmesh edit and optimize (wiki workflow).

### Layout blob (planned, SkyMP-friendly)

Serialize placements + nav graph + seed/profile hash so peers can verify or skip full regen. Format TBD in a later ADR.

---

## Failure modes

| Failure | Handling |
| --- | --- |
| Empty library / missing type | Abort with clear native/Papyrus error |
| No block fits exit | Prefer `end`; if entrance type missing, abort |
| Overlap exhaustion | Backtrack; then regenerate with new subseed |
| Nav stitch gaps | Log gaps; offline path still allows CK fix |
| Nondeterminism | Treat as bug — fix iteration order |

## Related docs

- [overview.md](overview.md)  
- [tile-model.md](tile-model.md)  
- [guides/procedural-generation.md](../guides/procedural-generation.md)  
