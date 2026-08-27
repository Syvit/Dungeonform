# Guide: Block authoring

This expands Mundusform’s `docs/MundusBlockGuide` and the [Adding new blocks](https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks) wiki for Dungeonform authors.

> **Status:** Authoring rules below are **inherited** and remain the source of truth until Dungeonform ships a newer schema. Procedural tags/weights are **planned** — see end of this doc.

## MundusBlockGuide (upstream, verbatim intent)

1. Place the hall of the type you are joining at `0,0,0` with rotation `0,0,0`.  
2. Build on a grid of the size of your navmesh.  
3. Try to only rotate objects on the **Z** axis. X and Y are unreliable.  
4. (Offline export path) Edit the navmesh in the Creation Kit, save, then optimize.

## Recommended workflow

### A. Fast path — cell snapshot + player navmesh (inherited tools)

1. In a disposable interior cell, assemble the tile visually (kit pieces, clutter).  
2. Align the **entrance hall piece** at the origin, facing +Y.  
3. Use the **player navmesh tool** to walk the floor and lay joined quads of a **single** size.  
4. Run the **cell snapshot** tool to capture refs into block JSON.  
5. Hand-edit JSON: set `type`, entrance, exits, bounding box; prune junk refs.  
6. Drop the block into the tileset library folder and reload (exact reload hook TBD after Phase 1 ingest).

### B. Hand-authored JSON

Use when snapshot noise is high or you need precise exits. Start from a known-good block and change form ids / exit offsets.

## Geometry checklist

| Check | Why |
| --- | --- |
| Entrance at ~`(0,0,0)`, facing +Y | Engine rotates whole block from exits |
| Bounding box covers footprint with a little margin | Prevents overlapping halls |
| Exit positions sit on the nav/grid | Next piece snaps cleanly |
| Exit `bearing` matches turn | Corners must yaw the child 90/180/270 |
| One nav `tileSize` for the tileset | Stitcher reliability |
| Nav centers on grid | Reduces gaps after merge |
| No reliance on X/Y mesh rotation | Upstream flaky |

## Choosing `type`

| Type | Author intent |
| --- | --- |
| `entrance` | Only at dungeon start; usually one-way into a hall |
| `hall` | 1-way, 2-way, corners, T, X — connectivity tissue |
| `room` | Gameplay space; often 1–3 exits back to halls |
| `exit` | Run goal; may be a room-shaped piece with special tag later |
| `end` | Dead-end cap; must match common entrance sockets |

**Minimum tileset:** entrance + straight hall + room + exit (+ ends for every open socket style you use).

## Exits and transitions

- Exit `entranceTypeName` is the **child’s** required entrance id, not necessarily this block’s mesh name.  
- Use mismatched entrance/exit types for **tileset transitions** (cave mouth → Dwemer hall).  
- Every non-`end` block should expose exits the generator can actually satisfy with your library.

## Forms & plugins

- Prefer vanilla `Skyrim.esm` / DLC plugins when possible for portable libraries.  
- Form ids are **decimal**, load-order stripped.  
- Keep clutter density reasonable; generation multiplies cost with block count.  
- Avoid scripts on every ref unless the host mod needs them — prefer host-side spawns for enemies/loot (**planned** separation).

## Navmesh authoring tips

1. Match tile size to hallway width practice in your set (Mundusform examples often use `128`).  
2. Cover the walkable floor completely; leave no diagonal “missing corner” at doorways.  
3. After SSEEdit import, follow the wiki: small CK navmesh edit → save → optimize.  
4. Do not mix sizes inside one tileset until a future micro-tile stitcher lands.

## Bounding boxes

- Measure in XY only.  
- Include wall thickness so adjacent halls don’t z-fight or clip.  
- Too tight → overlaps accepted incorrectly; too loose → sparse, unnatural layouts.

## Testing a single block

1. Library containing: your block + stubs for every exit socket + `end`.  
2. Force a tiny profile (one room) or use the toolbench spawn.  
3. Verify: entrance alignment, yaw on corners, nav continuity, no AABB rejects on valid straight builds.  
4. Capture SSEEdit output once offline path is available and inspect in CK.

## Planned authoring extras (Dungeonform)

When the object schema lands ([json-schema.md](../api/json-schema.md)):

- Add `id`, `tags`, `weight`.  
- Tag boss/treasure rooms so the graph generator can place them on the critical path.  
- Document socket names for WFC adjacency.  
- Optional validation command (Phase 5 tooling) to lint exits vs library coverage.

## References

- Upstream guide file: Mundusform `docs/MundusBlockGuide`  
- Wiki: https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks  
- Data model: [tile-model.md](../architecture/tile-model.md)  
