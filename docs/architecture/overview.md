# Architecture overview

Status: **design scaffold**. No plugin binary or sources live in this repo yet. Components marked **inherited** exist in Mundusform; **planned** are Dungeonform targets.

## Big picture

```text
                    ┌─────────────────────┐
                    │  Tile / Block JSON  │  (library on disk)
                    └──────────┬──────────┘
                               │
┌──────────────┐    ┌──────────▼──────────┐    ┌────────────────────┐
│ Papyrus API  │───▶│  SKSE plugin core   │───▶│ Layout + spawn /   │
│ (planned)    │    │  Undaunted/* today  │    │ SSEEdit export     │
└──────────────┘    └──────────┬──────────┘    └────────────────────┘
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
        Generator         Navmesh           Form placement
        (planned rich;    stitcher          (inherited PlaceAtMe-
         inherited rift)  (inherited)        style refs)
```

## Components

### 1. SKSE plugin core — inherited base, planned rename/packaging

Mundusform’s gameplay/plugin logic lives under `Undaunted/` (historical naming), alongside SKSE scaffolding (`skse64*`, `common`, `xbyak`). Notable types/files:

| Symbol / file | Role |
| --- | --- |
| `Block` / `BlockLibary` (`BlockLibary.h`) | Tile definition + library (note original spelling `Libary`) |
| `FormRefList` | Placed forms (plugin, form id, transform, scale) |
| `TileList` / `Tile` (`NavmeshTool`) | Nav quads and exits |
| `BoundingBox` | Overlap rejection |
| `RiftManager::BuildRift` | Build dungeon into a target cell/worldspace |
| `NavMeshTool` | Player-walk navmesh authoring |
| `SpawnUtils` / `LocationUtils` | Placement helpers |

Dungeonform will treat this as the **ingest baseline**, then evolve the generator and public API without claiming those APIs already exist here.

### 2. Tile library — inherited format, planned schema evolution

Blocks are JSON (array-shaped in current Mundusform wiki). Authors produce them by hand or via **cell snapshot**. Libraries are grouped by tileset (e.g. Dwemer, Snow Elf) and **type** (`entrance`, `hall`, `room`, `exit`, `end`).

See [tile-model.md](tile-model.md) and [json-schema.md](../api/json-schema.md).

### 3. Generator — inherited linear; planned graph / WFC-style

**Inherited:** `BuildRift` walks a constrained sequence and caps open exits with `end` tiles, rotating blocks to match exit bearings and rejecting overlaps via bounding boxes.

**Planned:** a seedable layout engine that builds a connection graph (rooms + corridors) or applies Wave Function Collapse / constraint solving over tile sockets. See [ADR 0002](../decisions/0002-tile-graph-generator.md) and [pipeline.md](pipeline.md).

### 4. Navmesh stitcher — inherited

Each block carries a list of nav tiles (center + size). On build, adjacent tiles are joined into a single navmesh suitable for export. Mundusform recommends a uniform tile size per tileset. After SSEEdit import, a light Creation Kit navmesh edit/optimize is still part of the documented offline workflow.

### 5. SSEEdit export — inherited

Capture/export produces a Pascal script (e.g. `UndauntedRift.pas` under the SKSE documents folder) applied in SSEEdit to inject refs + navmesh into a cell. Output is standard ESP data — no permanent runtime dependency on the tool for offline use.

### 6. Papyrus API — partially inherited; planned dungeon surface

Mundusform exposes native calls used by its toolbench / rift flow (e.g. build toward a target reference). Dungeonform plans a clearer dungeon-oriented surface: `SetSeed`, `BuildDungeon`, profile selection, query layout metadata. See [papyrus.md](../api/papyrus.md).

### 7. Authoring tools — inherited

- **Player navmesh tool** — walk a cell; lay joined quads; export.  
- **Cell snapshot** — capture refs in the current cell into block JSON.  
- **In-game toolbench** (Mundusform) — spawn/rotate dungeon near Whiterun for capture.

These remain first-class for library growth even when generation becomes fully procedural.

### 8. datafiles — inherited pattern

Mundusform ships `datafiles/` for ESP, scripts, and JSON configs. Dungeonform will mirror that layout when code is ingested (`Phase 1`).

## Trust boundaries

- **SKSE plugin** — privileged native code; validates JSON and form lookups.  
- **Papyrus** — thin orchestration; no layout math.  
- **JSON libraries** — untrusted content; must validate schema, form ids, and geometric consistency.  
- **SSEEdit scripts** — generated artifacts; review before applying to shipping ESPs.

## Deployment shapes

| Shape | Use case |
| --- | --- |
| Offline tool | Generate → SSEEdit → CK polish → ship ESP |
| Runtime host | Quest/mod calls `BuildDungeon` into a staging cell |
| SkyMP (planned) | Server or authority picks seed; peers regenerate or receive layout blob |

## Related docs

- [pipeline.md](pipeline.md) — stage-by-stage flow  
- [tile-model.md](tile-model.md) — data structures  
- [vision.md](../vision.md) — product goals  
