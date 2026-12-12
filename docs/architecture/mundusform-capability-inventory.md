# Mundusform capability inventory (GP-1.3)

Inventory of the vendored tree [`vendor/Mundusform`](../../vendor/Mundusform) @ `4f7b2fb`. Paths are relative to that root unless noted.

Product use in Dungeonform: **authoring / bake** ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)), not endless runtime PlaceAtMe for players.

---

## Papyrus natives

Script: `datafiles/Source/Scripts/Mundusform_SystemScript.psc`  
Registration: `Undaunted/MyPlugin.cpp` → `RegisterFuncs` on script name **`Mundusform_SystemScript`**.

| Native | Signature (Papyrus) | C++ hook | Role |
| --- | --- | --- | --- |
| `InitSystem` | `bool InitSystem(int playerLevel)` | `hook_InitSystem` | Load settings, navmesh init, rifts, **blocks**, world list |
| `GetPlayerWorldSpaceName` | `string` | `hook_GetPlayerWorldSpaceName` | Current worldspace name |
| `isPlayerInWorldSpace` | `bool (String)` | `hook_isPlayerInWorldSpace` | Worldspace check |
| `SetConfigValue` | `(string key, string value)` | `hook_SetConfigValue` | Override config at runtime |
| `GetConfigValueInt` | `int (string key)` | `hook_GetConfigValueInt` | Read int config |
| `GetModForm` | `int (String ModName, int FormId)` | `hook_GetModForm` | Resolve load-order form id |
| `SpawnRift` | `ObjectReference[] (ObjectReference ref)` | `hook_SpawnRift` | **Generate + place** dungeon at ref (`BuildRift`) |
| `GetRiftRotations` | `float[]` | `hook_GetRiftRotations` | Last build rotations |
| `GetRiftReferences` | `ObjectReference[]` | `hook_GetRiftReferences` | Last build refs |
| `CaptureArea` | `()` | `hook_CaptureArea` | Export cell → **`UndauntedRift.pas`** |
| `CaptureNavTile` | `()` | `hook_CaptureNavTile` | Mark nav quad under player |
| `ExportNavMesh` | `()` | `hook_ExportNavMesh` | JSON-oriented capture path (`CaptureAreaJson`) |

### Author-facing magic effects (Papyrus)

| Script | Behavior |
| --- | --- |
| `Mundusform_CaptureAreaEffect.psc` | Calls `CaptureArea()`; notifies `UndauntedRift.pas` saved |
| `Mundusform_NavTileCapture.psc` | Player nav tile capture |
| `Mundusform_ExportNavMesh.psc` | Export navmesh helper |
| `Mundusform_RiftDoor.psc` | Rift door behavior |

Compiled `.pex` live under `datafiles/Scripts/`.

---

## Data load paths (runtime)

Resolved from Skyrim `Data/` (or MO2 virtual Data):

| Path | Loader | Notes |
| --- | --- | --- |
| `Data/Mundusform/Settings.json` | `StartupManager::LoadSettings` | Array of `[key, value, description]` |
| `Data/Mundusform/Blocks/*.json` | `StartupManager::LoadBlocks` | **Top-level files only** (no `disabled/`, `old/`) |
| `Data/Mundusform/Rifts/*.json` | `StartupManager::LoadRifts` | Preauthored ref lists (legacy) |
| `SKSE/Plugins/Mundusform.dll` | SKSE | Plugin binary |
| `Mundusform.esp` | Game/CK | Plugin |

Vendored samples: `datafiles/Mundusform/…` and `datafiles/Mundusform.esp`.

### Settings keys (from shipped Settings.json)

| Key | Default (sample) | Meaning |
| --- | --- | --- |
| `NavmeshToolResolution` | 128 | Capture quad size |
| `BaseNavmeshResolution` | 64 | Stored quad size |
| `NavmeshCorriderHeight` | 512 | Vertical join distance |
| `RiftGenerationRooms` | 3 | Room budget |
| `RiftGenerationHallLength` | 5 | Halls between rooms |
| `RiftGenerationRoomAttempts` | 50 | Room place retries |
| `RiftGenerationBreaker` | 100 | Block place breaker |
| `RiftGenerationTotalAttempts` | 10 | Full rift retries |
| `BoundingBoxCheck` | 1 | Overlap tests |
| `ShowBoundingBox` | 0 | Debug crystals |

---

## C++ module map (`Undaunted/`)

| File | Responsibility |
| --- | --- |
| `main.cpp` / `SKSELink.*` | SKSE plugin bootstrap |
| `MyPlugin.*` | Papyrus native registration |
| `StartupManager.*` | JSON load: settings, blocks, rifts |
| `BlockLibary.*` | `Block` + `BlockLibary` (spelling upstream) |
| `RiftManager.*` | `SetBlockLibary`, `BuildRift`, placement |
| `NavmeshTool.h` / `NavMeshTool.cpp` | `Tile`, `MarkTile`, `ExportNavmesh*` |
| `BoundingBoxs.*` | AABB overlap |
| `FormRefList.*` / `RefList.*` | Form + live ref lists |
| `SpawnUtils.*` | Spawn helpers / rift spawn |
| `LocationUtils.*` | World cells, **`CaptureArea`**, rift markers |
| `ConfigUtils.*` | Key/value config + bad regions |
| `WorldCellList.*` | World/cell enumeration |
| `RiftList.*` / `RiftManager` | Rift storage |
| `addrlib/` | Runtime address helpers |
| `RSJparser.tcc` | JSON parse |
| `exports.def` | DLL exports |

Internal C++ namespace remains **`Undaunted`** (legacy).

---

## Generation & bake entrypoints

```text
InitSystem
  → LoadSettings / InitNavmesh / LoadRifts / LoadBlocks / BuildWorldList
SpawnRift(startRef)
  → BuildRift(...)   # RiftManager — place blocks + MarkTile
CaptureArea
  → writes Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas
  → includes ExportNavmeshChunk in the .pas stream
SSEEdit
  → apply UndauntedRift.pas to target CELL / plugin
Creation Kit + CKPE
  → load ESP, small navmesh edit, save, optimize
```

Export file (hardcoded):

```text
%USERPROFILE%\Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas
```

Log returns to `Undaunted.log` in the same SKSE folder after capture.

---

## Block JSON contract (array)

Loaded by `LoadBlocks` — see [ADR 0004](../decisions/0004-mundusform-block-format-and-upload.md) and [prior-art/mundusform.md](../../research/prior-art/mundusform.md).

| Index | Content |
| --- | --- |
| 0 | `[type, ox, oy, oz]` |
| 1 | bbox `[x, y, width, height]` |
| 2 | entrance `[tilesetId, x, y, z, tileSize]` |
| 3 | forms `[[esp, formIdDec, x,y,z, rx,ry,rz, scale], …]` |
| 4 | nav quads `[[x,y,z,size], …]` |
| 5 | exits `[[entranceType, x,y,z, size, bearing], …]` |

Sample: `datafiles/Mundusform/Blocks/DweFacadeHallSm1way01.json`.

---

## Toolbench flows (authoring)

| Flow | How |
| --- | --- |
| Generate dungeon (preview) | In SE: pillar / `SpawnRift` at marker |
| Bake to ESP | Capture Area power → `.pas` → SSEEdit Edit Scripts |
| Author a block | Build cell → Capture / snapshot + nav walk → hand-edit JSON → drop in `Blocks/` |
| CK polish | Open baked ESP with **CKPE**; navmesh touch-save |

Dungeonform offline preview (no SE): `tools/dungeonform_gen` + `examples/tiles` (draft object schema — not `LoadBlocks` format).

---

## Packaging implications (Dungeonform)

| Ship for authors | Ship for players (baked variety) |
| --- | --- |
| Mundusform.dll + ESP + Blocks + Scripts (toolbench) | Pre-baked cells / ESP(s) from batch bake |
| Settings.json | Optional light encounter/loot variance only |

See [ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md).

---

## Related docs

- [mundusform-build.md](../guides/mundusform-build.md)  
- [golden-bake-pipeline.md](../guides/golden-bake-pipeline.md)  
- [block-authoring.md](../guides/block-authoring.md)  
- [creation-kit-integration.md](../guides/creation-kit-integration.md)  
