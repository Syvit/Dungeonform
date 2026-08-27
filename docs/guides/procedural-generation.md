# Guide: Procedural generation

How the Dungeonform generator is **intended** to work for tile authors and plugin developers. Contrast with Mundusform’s inherited rift walk where noted.

## Mental model

Authors do **not** place a whole dungeon. They author **tiles** (blocks) with sockets. The generator, given a **seed** and **profile**, chooses and orients tiles so sockets meet, footprints don’t overlap, and navmesh can be stitched.

```text
Profile (size, tileset, tags)
        + Seed  ──►  Layout graph  ──►  Tile binding  ──►  Nav + emit
Library (blocks)
```

## For tile authors

### What you control

- Mesh/ref content and clutter  
- Entrance + exits (socket types and bearings)  
- Bounding box and nav quads  
- Block `type` (and later `tags` / `weight`)

### What you don’t control

- Absolute world positions (engine places you)  
- Final yaw (derived from parent exit bearing)  
- How many times your tile appears (profile + weights + constraints)

### Authoring for good proc-gen

1. **Complete socket coverage** — every exit type you emit must be satisfiable by some entrance in the library (or an `end`).  
2. **Orthogonal vocabulary** — prefer a small set of hall connectors (I, L, T, X) over one-off snowflakes.  
3. **Tag rare content** (planned) — `boss`, `treasure`, `transition` so the graph can place them deliberately.  
4. **Keep footprints honest** — lying bounding boxes cause overlaps or ugly gaps.  
5. **Design at grid resolution** — same as nav tile size.

See [block-authoring.md](block-authoring.md).

## For developers

### Inherited behavior (`BuildRift`)

Mundusform builds a mostly fixed narrative path and caps leftovers. Useful as:

- Smoke test for placement, rotation, nav stitch, export  
- Regression oracle when refactoring  

Do not assume it explores large topology spaces.

### Planned behavior (Dungeonform)

See [ADR 0002](../decisions/0002-tile-graph-generator.md) and [pipeline.md](../architecture/pipeline.md).

1. **Seeded RNG** — all choices through a documented PRNG stream.  
2. **Topology sample** — room count, optional loops, critical-path length from profile ranges.  
3. **Graph embedding** — assign approximate positions / socket directions on a coarse grid.  
4. **Tile binding** — for each graph edge/node, pick a weighted block whose sockets fit; backtrack on failure.  
5. **Repair** — cap with `end`, enforce entrance→exit reachability.  
6. **Nav merge + emit**.

Optional later: WFC over local adjacency where graph embedding is too rigid for ornate tilesets.

### Profiles (planned)

Example fields (illustrative — not shipped):

| Field | Role |
| --- | --- |
| `tileset` | Library filter |
| `seed` | Or passed separately via API |
| `targetRooms` | Soft range `[min, max]` |
| `allowLoops` | Cycles vs tree |
| `requiredTags` | Must place at least one block with tag |
| `forbiddenTags` | Never place |
| `maxFootprint` | World XY budget |

### Determinism contract

Same `(seed, profile, library hash)` ⇒ same placement list. Library hash should include block ids and geometric fields so silent JSON edits change outcomes explicitly.

## Debugging a bad layout

| Symptom | Likely cause |
| --- | --- |
| Always same shape | Still on rift walk; or seed ignored |
| Open holes in nav | Mixed tile sizes / incomplete navlist |
| Overlaps | Bounding box too small; backtrack depth too low |
| Dead generator | Missing `end` or hall for a socket |
| Corners face wrong way | Exit bearing wrong; authored facing not +Y |

Log (planned): per-placement block id, yaw, reject reason, open-exit queue depth.

## Relationship to gameplay hosts

Dungeonform stops at **geometry + nav (+ optional export)**. Hosts (Undaunted-like mods, SkyMP game modes) should:

- Pick seed/profile  
- Call build  
- Spawn enemies/loot via their own systems using markers or volume queries (**planned** helper queries on the API)

## Related docs

- [vision.md](../vision.md)  
- [papyrus.md](../api/papyrus.md)  
- [tile-model.md](../architecture/tile-model.md)  
