# Prior art: Mundusform

**Repos:** [hefftv/Mundusform](https://github.com/hefftv/Mundusform) (fork of [kaosnyrb/Mundusform](https://github.com/kaosnyrb/Mundusform))  
**License:** MIT  
**Role for Dungeonform:** closest working Skyrim SE proof that JSON tile blocks + runtime stitch + SSEEdit export can produce a navmeshed interior cell.

Status tags: `[FACT]` from README/wiki/source; `[SPECULATION]` inferred; `[UNKNOWN]` needs verification against a live build.

---

## What it is

Mundusform is an **SKSE plugin worldbuilding tool**, not a gameplay mod. It:

1. Defines **blocks/tiles** as JSON.
2. **Procedurally stitches** blocks into a dungeon (“rift”) in-game.
3. Builds a **navmesh** from per-block nav quads.
4. **Captures** the result and emits an **SSEEdit Pascal script** (`.pas`) to bake refs + nav into an ESP.
5. Expects a final **CK navmesh touch-save** after import ([wiki: Generating a Dungeon](https://github.com/kaosnyrb/Mundusform/wiki/Generating-a-Dungeon)).

Split out from Undaunted because navmesh/dungeon tools were useful beyond rifts.

---

## Capability summary

| Area | Behavior | Notes |
|------|----------|--------|
| Block library | Load JSON blocks from `datafiles/Mundusform/Blocks/` | Dwemer + Snow Elf sample sets; many pieces; some under `disabled/` / `old/` |
| Layout algo | Queue-based growth: Entrance → halls/rooms → exit; side exits capped with `end` | See `RiftManager.cpp` `Work()` |
| Socket matching | Exit `exittype` string must match next block’s entrance type | Also matches block `type` (`hall`, `room`, …) |
| Overlap | 2D AABB list; reject placements that intersect | Exit probe boxes (64×64) also checked |
| Rotation | Blocks authored facing +Y; rotated by exit `bearing` (degrees Z) | Wiki: X/Y rotation on forms “flakey” |
| Navmesh | Per-block list of centered quads → `MarkTile` → export | Prefer one quad size per tileset |
| Player nav tool | Walk cell → join quads under feet → export | Independent of block gen |
| Cell snapshot | Capture refs in current cell for rapid block authoring | Pairs with nav tile capture |
| Export | SSEEdit script applied to target mod/cell | Output editable in CK; no runtime Mundusform dependency after bake |

### Generation pipeline (runtime)

```
JSON Blocks → BlockLibary → ShuffleDeck
     ↓
BuildRift / Work():
  place Entrance
  while exits && (rooms || halls remaining):
    pick exit → FindBlockWithJoin(exittype, hall|room)
    RotateAroundPivot(bearing) → TranslateBlock → BlockFitsExit?
    PlaceBlock (AABB + forms + MarkTile) → push main + side exits
  place exit deadend; close sideexits with end tiles
     ↓
PlaceAtMe all FormRefs at Target origin
     ↓
Papyrus Capture Area → UndauntedRift.pas → SSEEdit → CK navmesh save
```

Config knobs (via `ConfigUtils` / ini — exact keys used in `BuildRift`):

- `RiftGenerationTotalAttempts`
- `RiftGenerationRooms`
- `RiftGenerationHallLength`
- `RiftGenerationRoomAttempts`
- `RiftGenerationBreaker`
- `ShowBoundingBox`

Seed: `srand(time(NULL))` by default; comment shows fixed seed possible (`srand(1337)`). **Not exposed as a first-class API.** `[FACT]`

---

## File map (plugin + data)

Plugin sources live under `Undaunted/` (legacy naming from Undaunted split).

| Path | Role |
|------|------|
| `Undaunted/BlockLibary.h` / `.cpp` | `Block` + `BlockLibary` (note spelling **Libary**). Block holds `FormRefList`, nav `TileList`, exits `TileList`, entrance `Tile`, `BoundingBox`, `type`, `RotateAroundPivot` |
| `Undaunted/RiftManager.h` / `.cpp` | `SetBlockLibary`, `BuildRift`, deck shuffle, join/deadend find, translate/fit/place, `Work()` layout |
| `Undaunted/NavmeshTool.h` / `NavMeshTool.cpp` | `Tile` / `TileList` / `TileMap`, `Vert`/`Triangle` export structures, `InitNavmesh`, `MarkTile`, `ExportNavmesh` |
| `Undaunted/BoundingBoxs.h` / `.cpp` | AABB intersection for placement |
| `Undaunted/FormRefList.*`, `RefList.*` | Form ID + transform lists; live spawned refs |
| `Undaunted/ConfigUtils.*` | Generation config reads |
| `Undaunted/SpawnUtils.*`, `LocationUtils.*` | Placement helpers |
| `Undaunted/MyPlugin.*`, `main.cpp`, `SKSELink.*`, `StartupManager.*` | SKSE bootstrap / Papyrus native bridge |
| `datafiles/Mundusform/Blocks/*.json` | Block definitions |
| `datafiles/Source/Scripts/Mundusform_CaptureAreaEffect.psc` | Area capture → export script |
| `datafiles/Source/Scripts/Mundusform_ExportNavMesh.psc` | Navmesh export |
| `datafiles/Source/Scripts/Mundusform_NavTileCapture.psc` | Player/nav tile capture |
| `docs/MundusBlockGuide` | Authoring notes `[UNKNOWN]` full contents |

Also vendored in-repo: `skse64*`, `common`, `xbyak` — treat as SKSE build tree, not Dungeonform logic.

### JSON block schema (wiki + sample)

From [Adding new blocks](https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks) and `DweFacadeHallSm1way01.json`:

```json
[
  ["hall", 0, 0, 0],
  [-256, -256, 512, 512],
  ["DweFacadeHallSm1way01", 0, 0, 0, 128],
  [
    ["Skyrim.esm", 348439, 0, 0, 0, 0, 0, 0, 100]
  ],
  [
    [0, -256, 0, 128],
    [0, 0, 0, 128],
    [0, 256, 0, 128]
  ],
  [
    ["DweFacadeHallSm1way01", 0, 512, 0, 128, 0]
  ]
]
```

| Index | Meaning |
|-------|---------|
| 0 | `[type, ox, oy, oz]` — generation role: `Entrance`, `hall`, `room`, `exit`, `end`, … |
| 1 | Bounding box `[x, y, width, height]` (XY plane) |
| 2 | Entrance connector `[tilesetId, x, y, z, tileSize]` |
| 3 | Form list `[plugin, formIdDec, x,y,z, rx,ry,rz, scale%]` |
| 4 | Nav quads `[x, y, z, size]` — position is **center** |
| 5 | Exits `[entranceTypeNeeded, x,y,z, tileSize, bearingDeg]` |

Minimum tileset: Entrance, straight hall, room, exit. Remaining sockets closed with `end`.

---

## Gaps vs FULLY procedural generation

Mundusform proves the Skyrim pipeline. Gaps for Dungeonform’s “fully procedural” goal:

1. **Topology control is shallow** — main path + side branches with hall/room counts; no explicit graph grammar, loops, keys/locks, or multi-floor intent. Overlap handling is WIP (demo acknowledges self-crossing / leftover exits).
2. **Determinism** — time-based `rand`; shuffle deck; breakers abort/retry. Seed reproducibility not productized (`EXP-002`).
3. **Socket model is stringly-typed** — connector names + block types; no explicit socket geometry compatibility matrix, height deltas as first-class sockets, or typed tags beyond entrance string (`EXP-001`).
4. **Navmesh quality** — coarse quads; mixed sizes may fail to connect; CK still needs a manual navmesh edit after import. Vertical stitching / ramps need care.
5. **Rotation reliability** — Z bearing is the supported axis; form X/Y rot unreliable per wiki. Limits non-axis-aligned / pitched pieces.
6. **Authoring cost** — blocks still hand-authored (snapshot helps). No auto-socket detection from mesh collision.
7. **Runtime vs bake** — generation runs in SE via PlaceAtMe then export; not a headless offline generator. For large libraries / CI, offline gen may be desirable. `[SPECULATION]`
8. **Cell / perf budgets** — no documented hard cap enforcement in generator (ref count, triangle count, lighting). Relies on author judgment + breakers.
9. **Multiplayer** — README on hefftv fork: “Attempting to fit to SkyMP”; original kaosnyrb README does not emphasize this. Compatibility unfinished. See `constraints/skymp.md`.
10. **Tileset coverage** — sample Dwemer/SE ruins only; Nexus notes ask for community tileset expansion.
11. **Spelling/legacy** — `BlockLibary`, `Enterance` filenames — any reimplementation should normalize names carefully if parsing Mundusform JSON 1:1.

---

## Implications for Dungeonform

- **Reuse the data contract** where possible (JSON blocks + SSEEdit bake) to stay CK-editable.
- **Replace or wrap `Work()`** with a stronger layout engine that still emits the same “placed block transforms + nav quads” IR.
- **Treat nav stitch + export** as a separate validated subsystem (`algorithms/navmesh-stitching.md`).
- **First experiments:** socket compatibility rules + seeded reproducibility before fancy WFC.

---

## Open follow-ups

- `[MEASURE]` Max refs / nav tris in successful Mundusform exports before CK/engine pain.
- `[UNKNOWN]` Exact Papyrus native function surface exposed by the plugin.
- `[UNKNOWN]` Whether hefftv fork diverges from kaosnyrb beyond README SkyMP line (trees matched at last fetch — treat as same baseline until diffed).
- `[SPECULATION]` Offline C++/Rust generator emitting `.pas` without launching SE may speed iteration.
