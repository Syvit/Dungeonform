# ADR 0004: Mundusform-compatible tiles and block loading

- **Status:** Accepted  
- **Date:** 2026-08-27  
- **Tags:** tiles, mundusform, packaging, ingest  

## Context

Dungeonform scaffold docs introduced a **draft object schema** (`schemas/tile.schema.json`) and a **proposed pack layout** (`design/data/tile-pack-format.md` with `pack.json`, per-tile files, `refs/forms.json`). The offline Python generator (`dungeonform_gen`) uses that draft format under `examples/tiles/`.

The working upstream implementation lives in [Mundusform `Undaunted/`](https://github.com/hefftv/Mundusform/tree/master/Undaunted). On `InitSystem`, the plugin:

1. Loads `Data/Mundusform/Settings.json` → `ConfigUtils`  
2. Initializes navmesh tooling  
3. Loads `Data/Mundusform/Rifts/*.json` (preauthored ref lists)  
4. Scans **`Data/Mundusform/Blocks/*.json`** (top-level files only) into `BlockLibary`  
5. Exposes Papyrus natives on `Mundusform_SystemScript` (`SpawnRift`, `CaptureArea`, `CaptureNavTile`, …)

Each block file is a **positional JSON array** (type, bounding box, entrance socket, form refs, nav quads, exits) — not the Dungeonform object schema. See [mundusform prior art](../research/prior-art/mundusform.md) and a live sample: [`DweFacadeHallSm1way01.json`](https://github.com/hefftv/Mundusform/blob/master/datafiles/Mundusform/Blocks/DweFacadeHallSm1way01.json).

Authors asked how to “upload” new tiles. Upstream has **no registry or FOMOD tile slot** — you drop JSON files in `Blocks/` and restart / re-run `InitSystem`.

## Decision

### 1. Runtime tile contract = Mundusform blocks (unchanged)

**In-game and SKSE paths use Mundusform array JSON**, loaded from:

```text
Data/Mundusform/Blocks/<YourBlock>.json
```

- **One file = one block.** Filename is conventional; matching is by `type` and exit `exittype` strings inside the JSON.  
- **Only top-level `Blocks/` files load.** Subfolders like `disabled/` and `old/` in upstream are intentionally ignored by `LoadBlocks()` (`directory_iterator` on the folder root).  
- **Settings** stay at `Data/Mundusform/Settings.json` (array of `[key, value, description]`). Dungeonform packaging already mirrors this.  
- **Rifts** stay at `Data/Mundusform/Rifts/*.json` for preauthored templates until we explicitly deprecate them.

Preserve upstream Papyrus surface from `MyPlugin.cpp` on ingest (`InitSystem`, `SpawnRift`, `CaptureArea`, `CaptureNavTile`, `ExportNavMesh`, config getters/setters, `GetModForm`).

### 2. How authors add tiles (“upload”)

There is **no upload API**. Distribution model:

| Method | What happens |
| --- | --- |
| **MO2 / Vortex mod** | Publish a mod whose Data tree contains `Mundusform/Blocks/*.json` (and optional `Settings.json` overrides). Enable mod; launch SKSE; call `InitSystem` once per session. |
| **Manual / dev** | Copy JSON into `…/Data/Mundusform/Blocks/` or an MO2 mod folder with the same layout. |
| **GitHub / Nexus tile pack** | Zip or repo of block JSON files; users install as a separate mod **or** merge into their Dungeonform mod folder. |

**No hot reload:** blocks load at `InitSystem`. New files require a new game session (or re-init). Document this for authors.

Optional FOMOD profile **“Tile pack (Blocks only)”** may ship extra JSON under `Mundusform/Blocks/` — separate from core toolbench payload.

### 3. Draft Dungeonform schema = offline / graph layer only (for now)

`schemas/tile.schema.json` and `examples/tiles/` remain valid for:

- Offline layout experiments (`dungeonform_gen`)  
- CI and reachability tests  
- Future graph generator prototyping ([ADR 0002](0002-tile-graph-generator.md))

They are **not** what `StartupManager::LoadBlocks()` reads. Convergence path:

- **Phase 1 (GP-1.4):** adapter that maps Mundusform blocks ↔ graph IR (and optionally ↔ draft tile objects).  
- **Later:** optional export from object schema → Mundusform array JSON for runtime.

Do **not** replace Mundusform block JSON with object schema in `Blocks/` until the adapter and golden pipeline prove parity.

### 4. Packaging manifest additions (post GP-1.1)

Extend `packaging/manifest.json` with optional entries:

- `Mundusform/Blocks/` (sample subset or empty `.gitkeep` + author readme)  
- `Mundusform/Rifts/` (optional)  
- `SKSE/Plugins/Mundusform.dll` + `Mundusform.esp` (already stubbed)

`Dungeonform/layouts/` stays a **layout output sidecar** (offline generator results), not tile definitions.

### 5. Ingest scope from `Undaunted/`

Vendor and build as a unit ([GP-1.1](../management/GOALPOSTS.md)):

| Module | Keep | Notes |
| --- | --- | --- |
| `BlockLibary`, `RiftManager`, `NavmeshTool`, `BoundingBoxs` | Yes | Core stitch + placement |
| `StartupManager` | Yes | Settings / Blocks / Rifts load |
| `FormRefList`, `RefList`, `SpawnUtils`, `LocationUtils` | Yes | Capture + spawn |
| `ConfigUtils`, `WorldCellList`, `SKSELink`, `MyPlugin` | Yes | Config + Papyrus bridge |
| `RiftList` / rift spawn helpers | Yes | Undaunted legacy; harmless if unused |
| Internal namespace `Undaunted` | Yes (initially) | Rename is cosmetic; defer to avoid merge pain |

Spellings `BlockLibary`, `enterancetile` stay for binary/json compatibility until a deliberate breaking migration.

## Consequences

### Positive

- Tile authors can use existing [Mundusform block guide](https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks) and Nexus Dwemer/Snow Elf libraries **without waiting** for Dungeonform-specific tooling.  
- Clear answer to “how do I upload tiles?”: **install JSON under `Mundusform/Blocks/`**.  
- GP-1.4 golden pipeline has a concrete target: load real blocks, generate, capture, SSEEdit, CK.

### Negative / follow-ups

- Two tile representations until adapter lands (Mundusform array vs draft object schema).  
- FOMOD must document that tile packs are **separate mods or optional profiles**, not automatic in core zip.  
- Need author doc section: minimum tileset, socket naming, flat `Blocks/` folder rule.  
- Implement `mundusform_block.schema.json` (array shape) for CI validation — distinct from `tile.schema.json`.  
- BL: converter `dungeonform tile export --to mundusform` (backlog).

## References

- [Mundusform Undaunted sources](https://github.com/hefftv/Mundusform/tree/master/Undaunted)  
- [StartupManager::LoadBlocks](https://github.com/hefftv/Mundusform/blob/master/Undaunted/StartupManager.cpp)  
- [MyPlugin Papyrus registration](https://github.com/hefftv/Mundusform/blob/master/Undaunted/MyPlugin.cpp)  
- [Prior art: mundusform.md](../research/prior-art/mundusform.md)  
- [block-authoring.md](../guides/block-authoring.md)  
