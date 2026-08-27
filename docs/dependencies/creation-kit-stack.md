# Creation Kit / SE dependency stack

What you need before CK can load Dungeonform/Mundusform content and before in-game generation works.

Probe with: `.\tools\check-deps.ps1`

Companion survey (why each tool matters): [`companion-tools.md`](companion-tools.md).

## Tiers

| Tier | Meaning |
| --- | --- |
| **Required (toolbench)** | No golden-path CK/SSEEdit work without these |
| **Required (runtime gen)** | Needed once Mundusform/Dungeonform SKSE is vendored and built |
| **Recommended** | Strongly expected for sane iteration; missing = false negatives |
| **Situational** | Pull in when that workflow starts |

---

## Required — toolbench (bake → CK)

| Dependency | Role | Notes |
| --- | --- | --- |
| Skyrim Special Edition | Runtime + shared Data | Match CK branch (1.5 vs 1.6) |
| Creation Kit (Steam AppID **1946180**) | Edit ESP, navmesh polish | Install via Steam “Skyrim Special Edition: Creation Kit” |
| **[Creation Kit Platform Extended (CKPE)](https://www.nexusmods.com/skyrimspecialedition/mods/71371)** | CK stability, UI, navmesh window, multi-version support | **Hard dependency for all CK sessions.** Successor to [SSE CK Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/20061). Extract next to `CreationKit.exe` (not a Data mod). Prefer launching via `ckpe_loader.exe`. |
| Microsoft VC++ **2022** Redistributable (x64) | CRT for CKPE | CKPE install requirement |
| `bAllowMultipleMasterLoads=1` in `CreationKit.ini` | Load game + DLC + mod ESP | Or CKPE-equivalent setting |
| [SSEEdit / xEdit](https://www.nexusmods.com/skyrimspecialedition/mods/164) | Apply Mundusform `.pas` / future bake scripts | Edit Scripts folder must receive generated `.pas` |
| Mod Organizer 2 | Isolated Data deploy | Set executable **Overwrite Steam AppID = 1946180** for CK or CKPE will not see MO2 load order / may fail Steam DRM |
| Python 3.10+ | Offline generator + pytest | This repo’s CI path |

### CKPE install checklist (toolbench)

1. Delete old SSE Creation Kit Fixes / conflicting CK patch DLLs.  
2. Extract [CKPE release](https://github.com/Perchik71/Creation-Kit-Platform-Extended/releases) so `ckpe_loader.exe` sits beside `CreationKit.exe`.  
3. Pick **AVX2** vs **noAVX2** build for your CPU (Steam → Help → System Information).  
4. Launch with `ckpe_loader.exe` (or MO2 entry pointing at it) with AppID **1946180**.  
5. Keep Data paths short (< ~260 chars) — CKPE and CK will fatal on long loose paths ([FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended/wiki/CKPE-FAQ)).

CKPE is **not** a generator. It unblocks opening large procedurally filled interiors, navmesh edit/optimize, and surviving long authoring sessions. See [companion-tools.md](companion-tools.md#ckpe-benefits-we-rely-on).

---

## Required — runtime generation (after GP-1.1)

| Dependency | Role |
| --- | --- |
| SKSE64 (version-matched) | Host plugin DLL |
| Address Library for SKSE Plugins | Version-independent addresses (confirm Mundusform/Dungeonform build) |
| Vendored Mundusform / Dungeonform Data + DLL | In-game generate + capture |

---

## Recommended

| Dependency | Role | Why for Dungeonform |
| --- | --- | --- |
| [SSE Engine Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/17230) | Runtime crash/memory fixes | Playtesting generated cells without unrelated crashes |
| Champollion (or similar `.pex` decompiler) | Inspect compiled Papyrus | Reverse Mundusform scripts when inventorying GP-1.3 |
| xEdit **bundled** Edit Scripts | Large refs, worldspace moves, VMAD copy | Patterns for our bake exporter; post-process ESP |
| [Miscellaneous xEdit scripts](https://www.nexusmods.com/skyrimspecialedition/mods/56052) | FormID / worldspace helpers | ESP cleanup after procedural import |

---

## Situational companions

| Dependency | When |
| --- | --- |
| [FonixData / lip-sync fix](https://www.nexusmods.com/skyrimspecialedition/mods/40971) + FaceFXWrapper | Only if authoring voiced NPC dialogue in CK |
| Cathedral Assets Optimizer / BSA tools | Shipping compressed tile asset packs |
| [Undaunted](https://www.nexusmods.com/skyrimspecialedition/mods/35532) | Reference **host** for rift-style consumption of generated cells (not a build dep) |
| [Mundusform on Nexus](https://www.nexusmods.com/skyrimspecialedition/mods/37348) | Binary drop of upstream tool while GP-1.1 vendor is pending |

---

## Environment overrides for tooling

| Variable | Meaning |
| --- | --- |
| `DUNGEONFORM_SKYRIM_ROOT` | Game root containing `SkyrimSE.exe` / `CreationKit.exe` / `ckpe_loader.exe` |
| `DUNGEONFORM_SKYRIM_DATA` | `Data` folder (or MO2 mod folder used as Data root) |
| `DUNGEONFORM_SSEEDIT` | Path to `SSEEdit.exe` / `SSEEdit64.exe` / `xEdit64.exe` |
| `DUNGEONFORM_CKPE_LOADER` | Optional explicit path to `ckpe_loader.exe` |
| `DUNGEONFORM_RUN_SKSE` | `1` to enable SKSE integration tests |

## Provisional product decision (OQ-3)

**Bake-first for v1 authoring:** generate → SSEEdit → ESP → **CKPE-backed** CK nav polish. Runtime PlaceAtMe remains Phase 4 ([GP-4.*](../management/GOALPOSTS.md)). Offline layout JSON is the CI source of truth until SKSE parity ([ADR 0003](../decisions/0003-offline-generator-and-ck-packaging.md)).

## Notes

- Do not invent binary ESP/DLL in-repo; vendor Mundusform then mark manifest ESP/DLL entries `required: true`.
- Data payload install (`ck-install.ps1`) is separate from CKPE (root-of-game) install.
- Attribution: [`THIRD_PARTY.md`](../../THIRD_PARTY.md).
