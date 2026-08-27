# Dungeonform (Skyrim SE) — Nexus description draft

Paste into Nexus **Description**. Keep “modders resource / utility” framing — this is **not** a drop-in gameplay dungeon pack until ESP+DLL ship.

---

## Short summary

**Dungeonform** is a Mundusform-based toolbench for **fully procedural tile-based dungeon generation** for Skyrim Special Edition: seedable layouts, navmesh-aware tiles, SSEEdit bake path, and Creation Kit polish.

## Requirements

### Hard requirements (toolbench)

- Skyrim Special Edition
- [SKSE64](https://skse.silverlock.org/) (when the SKSE plugin is included in the download)
- [SSEEdit](https://www.nexusmods.com/skyrimspecialedition/mods/164) (bake `.pas` → ESP)
- Creation Kit (Steam AppID **1946180**)
- **[Creation Kit Platform Extended](https://www.nexusmods.com/skyrimspecialedition/mods/71371)** — install next to `CreationKit.exe` (not via this FOMOD)

### Recommended

- Mod Organizer 2 (set CK / CKPE executable **Overwrite Steam AppID = 1946180**)
- Address Library for SKSE Plugins (when using the DLL)
- SSE Engine Fixes (playtesting)

## What this is / is not

| Is | Is not |
| --- | --- |
| Modders resource / worldbuilding utility | A finished endless-dungeon gameplay mod |
| Data + (when built) SKSE plugin for generate/capture | A CKPE substitute |
| Compatible with Mundusform-style SSEEdit bake | Automatic perfect navmesh with zero CK work |

Upstream inspiration: [Mundusform](https://www.nexusmods.com/skyrimspecialedition/mods/37348) (MIT).

## Installation

1. Install with MO2/Vortex (FOMOD) **or** extract `00 Core` contents into a mod folder / `Data`.
2. Install **CKPE** separately into the game root.
3. Enable the mod; launch SE via SKSE when the plugin DLL is present.
4. For offline layout experiments, see the GitHub repo `tools/dungeonform_gen` and docs.

## Uninstall

Disable/remove the mod in your manager, or use the repo’s `tools/ck-uninstall.ps1` if you installed via that script’s stamp.

## Permissions

See GitHub `LICENSE` (MIT). Preserve Mundusform attribution (© Bryn Stringer 2020) when redistributing derived plugin code.

## Credits

- Bryn Stringer / kaosnyrb — Mundusform & Undaunted
- hefftv — Mundusform SkyMP-oriented fork
- perchik71 — Creation Kit Platform Extended
- xEdit / SSEEdit contributors

## Source

https://github.com/Syvit/Dungeonform

## Changelog

See GitHub `CHANGELOG.md` / Nexus Files tab notes for each upload.
