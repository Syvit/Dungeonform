# Creation Kit / SE dependency stack

What you need before CK can load Dungeonform/Mundusform content and before in-game generation works.

Probe with: `.\tools\check-deps.ps1`

## Required vs recommended

| Dependency | Role | Required for |
| --- | --- | --- |
| Skyrim Special Edition | Runtime + Data | Playing / CK content |
| Creation Kit (matching SE branch) | Edit ESP, navmesh | CK open, nav polish |
| `bAllowMultipleMasterLoads=1` | Multi-master load | Game + DLC + mod ESP |
| [CKPE](https://github.com/Perchik71/Creation-Kit-Platform-Extended) / SSE CK Fixes | CK stability | Practical CK sessions |
| SKSE64 (version-matched to runtime) | Script extender + plugin host | In-game generate |
| Address Library for SKSE Plugins | Version-independent addresses | Many modern SKSE plugins (confirm per build) |
| Microsoft VC++ x64 redistributable | CRT | CK fixes / native tools |
| SSEEdit (xEdit) | Apply Mundusform `.pas` scripts | Bake pipeline |
| Mod Organizer 2 | Isolated mod Data | Safe install/uninstall |
| Papyrus compiler (ships with CK) | Compile `.psc` | Script changes |
| Python 3.10+ | Offline generator + pytest | CI / local gen (this repo) |

## Environment overrides for tooling

| Variable | Meaning |
| --- | --- |
| `DUNGEONFORM_SKYRIM_ROOT` | Game root containing `SkyrimSE.exe` / `CreationKit.exe` |
| `DUNGEONFORM_SKYRIM_DATA` | `Data` folder (or MO2 mod folder used as Data root) |
| `DUNGEONFORM_SSEEDIT` | Path to `SSEEdit.exe` / `xEdit64.exe` |
| `DUNGEONFORM_RUN_SKSE` | `1` to enable SKSE integration tests |

## Provisional product decision (OQ-3)

**Bake-first for v1 authoring:** generate → SSEEdit → ESP → CK nav polish. Runtime PlaceAtMe remains Phase 4 ([GP-4.*](../management/GOALPOSTS.md)). Offline layout JSON is the CI source of truth until SKSE parity ([ADR 0003](../decisions/0003-offline-generator-and-ck-packaging.md)).

## Notes

- Do not invent binary ESP/DLL in-repo; vendor Mundusform then mark manifest ESP/DLL entries `required: true`.
- CK path length limits (~260) apply; keep mod folders shallow ([CKPE FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended/wiki/CKPE-FAQ)).
