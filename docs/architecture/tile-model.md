# Tile / block data model

Status: **inherited** structures from Mundusform `Block` / wiki JSON, plus **planned** extensions for richer procedural generation.

## Core type: `Block` (inherited)

From Mundusform `Undaunted/BlockLibary.h` (spelling `BlockLibary` is upstream):

| Field | Type (conceptual) | Role |
| --- | --- | --- |
| `type` | string | Generation role: `entrance`, `hall`, `room`, `exit`, `end`, … |
| `boundingbox` | `BoundingBox` | XY origin + width/height for overlap tests |
| `enterancetile` | `Tile` | Entrance socket (tileset id + pose); wiki spelling “enterance” |
| `reflist` | `FormRefList` | Static refs that make up the piece |
| `navlist` | `TileList` | Navmesh quads (center + size) |
| `exitslist` | `TileList` | Connection sockets for the next block |
| `RotateAroundPivot` | method | Z-rotate forms, nav, exits around a pivot |

`BlockLibary` is a growable array of `Block` with `AddItem` / `SwapItem`.

## Conceptual diagram

```text
        exitslist[i]  ──►  next block entrance must match type + bearing
              │
   ┌──────────┴──────────┐
   │       Block         │
   │  type = "hall"      │
   │  bounding box       │
   │  enterancetile ◄────┼── parent exit snaps here (authored at ~0,0,0)
   │  reflist (meshes)   │
   │  navlist (quads)    │
   └─────────────────────┘
```

## Forms (`FormRefList`) — inherited

Each form entry (wiki JSON shape):

```text
[ pluginName, formIdDecimal, x, y, z, rotX, rotY, rotZ, scalePercent ]
```

Notes:

- `formIdDecimal` is the form id **without** load-order nibble (same convention as Undaunted bounties).  
- Anything `PlaceAtMe`-able can appear.  
- **Rotate on Z only** when authoring; X/Y rotations are unreliable (MundusBlockGuide + wiki).  
- Scale is percentage (100 = 1.0).

## Nav tiles (`TileList`) — inherited

Wiki shape per tile:

```text
[ x, y, z, tileSize ]
```

- Position is the **center** of the quad.  
- Prefer **one `tileSize` per tileset**; mixed sizes may fail to stitch.  
- Grid authoring: build content on a grid matching navmesh tile size.

## Exits — inherited

Wiki shape:

```text
[ entranceTypeName, x, y, z, tileSize, bearingDegrees ]
```

- `entranceTypeName` must match the next block’s entrance tileset/socket id (can differ from this block’s entrance to create **transitions**, e.g. cave → Dwemer).  
- `bearingDegrees` tells the engine how to yaw the attached block (e.g. `90` for a right turn).  
- Rotation applies to forms, navmesh, and nested exits of the child.

Example straight hall exit (wiki): attach 512 units along +Y:

```json
["DweFacadeHallSm1way01", 0, 512, 0, 128, 0]
```

Example corner (wiki):

```json
["DweHallBg1way01", 768, 0, 0, 128, 90]
```

## Entrance tile — inherited

Wiki shape:

```text
[ entranceTypeName, x, y, z, tileSize ]
```

Authors should keep offset at `0,0,0` and face **north (+Y)** so the generator can own orientation.

## Bounding box — inherited

Wiki shape:

```text
[ x, y, width, height ]
```

Used only for 2D footprint collision between blocks (Z stacking / multi-level is out of scope until a later ADR).

## Block types (generation vocabulary) — inherited

Minimum viable tileset (wiki):

| Type | Role |
| --- | --- |
| `entrance` | Start of dungeon / rift |
| `hall` | Corridor connectors |
| `room` | Chambers / content beats |
| `exit` | Goal / egress |
| `end` | Cap leftover open exits |

Mundusform’s default walk: entrance → hall → room → hall → exit, then `end` for leftovers.

## Planned extensions (Dungeonform)

These are **not** in Mundusform’s published block format yet; schema will version carefully.

| Extension | Purpose |
| --- | --- |
| Stable `id` string | Reference blocks from profiles without array index |
| `tags[]` | e.g. `boss`, `treasure`, `tight`, `dwemer`, `vertical-forbidden` |
| `weight` | Seeded weighted pick among candidates |
| `sockets` named | Explicit socket ids beyond single entrance type string |
| `min/maxCount` | Per-run budgets for rare rooms |
| `adjacency` rules | Optional WFC-style allowed neighbors |
| Schema `version` | Migrate wiki arrays → object JSON |

Until migration, Dungeonform should **read the inherited array JSON** and optionally emit the richer object form.

## Coordinate & rotation conventions

| Rule | Detail |
| --- | --- |
| Units | Skyrim interior units |
| Forward | +Y when authored |
| Up | +Z |
| Yaw | Degrees around Z; engine applies exit bearings |
| Pivot | Entrance / documented pivot for `RotateAroundPivot` |

## Library indexing (runtime)

**Inherited:** load all blocks into `BlockLibary`; filter by `type` during build.

**Planned:** secondary indexes:

- by entrance socket → candidate blocks  
- by tags → profile filters  
- by tileset prefix → multi-tileset dungeons with transition pieces  

## Related docs

- [json-schema.md](../api/json-schema.md) — on-disk shapes  
- [block-authoring.md](../guides/block-authoring.md) — how to build pieces  
- [pipeline.md](pipeline.md) — how the model is consumed  
