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

Full guide: **[docs/guides/installation.md](../../docs/guides/installation.md)**

Short version:

1. Install the mod with MO2 or Vortex (FOMOD), or drop the `00 Core` files into a mod folder.
2. Install **CKPE** separately — it goes in your game folder, not inside this mod.
3. Enable the mod. When the SKSE plugin is included, launch Skyrim through SKSE.
4. For layout experiments without the game, use the offline tool in the GitHub repo (`tools/dungeonform_gen`).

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
