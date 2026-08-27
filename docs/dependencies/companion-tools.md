# Companion tools that unblock Dungeonform

Survey of mods/scripts around the **generate → bake → CK → playtest** loop. CKPE is elevated to a **hard toolbench dependency**; the rest are companions that remove specific friction.

Last reviewed: 2026-08-27.

---

## CKPE — benefits beyond “don’t crash”

[Creation Kit Platform Extended](https://www.nexusmods.com/skyrimspecialedition/mods/71371) ([GitHub](https://github.com/Perchik71/Creation-Kit-Platform-Extended)) continues [SSE Creation Kit Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/20061).

| Benefit | Why it matters for Dungeonform |
| --- | --- |
| Crash / assert reduction | Procedural interiors + dense REFRs are CK stress tests |
| Faster plugin load | Iterate ESP after each SSEEdit bake |
| Navmesh window patches | Mundusform wiki **requires** CK navmesh touch-save/optimize after import |
| Multi-master / ESP-as-master workflows | Generated plugins sit on Skyrim + DLCs |
| Object window filters / UX | Finding markers, statics, nav islands in huge cells |
| CK 1.5 **and** 1.6 support | Team members on different game branches |
| Path / archive handling fixes | Loose JSON packs + BSAs under MO2 |
| Modular LGPL platform | We can track specific patches (e.g. NavMeshWindow) against our pain points |

**Install:** game root next to `CreationKit.exe`, launch `ckpe_loader.exe`. Not installed via `ck-install.ps1` (that script only manages Data payload).

**MO2:** Overwrite Steam AppID **`1946180`** or CK/CKPE will not see the VFS load order ([CKPE FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended/wiki/CKPE-FAQ)).

---

## Bake / xEdit companions

| Tool | Link | How it helps |
| --- | --- | --- |
| **SSEEdit (xEdit)** | [Nexus 164](https://www.nexusmods.com/skyrimspecialedition/mods/164) | Host for Mundusform `UndauntedRift.pas` and our future bake scripts |
| **xEdit scripting API** | [Tome of xEdit](https://tes5edit.github.io/docs/13-Scripting-Functions.html) | `ElementAssign`, `wbCopyElementToFile`, batch REFR creation — model for offline JSON → ESP |
| **Skyrim SE – Generate Large References.pas** | Ships with xEdit | If we ever emit exterior/worldspace content, RNAM large-ref data |
| **Worldspace move references…pas** | Ships with xEdit | Relocate baked refs between cells/worldspaces during experiments |
| **Skyrim – Copy VMAD subrecord.pas** | Ships with xEdit | Preserve scripts on copied refs when stitching packs |
| **Miscellaneous xEdit scripts** | [Nexus 56052](https://www.nexusmods.com/skyrimspecialedition/mods/56052) | FormID renumber / worldspace landscape helpers for cleanup |
| **Base Object Swapper xEdit scripts** | [Nexus 96886](https://www.nexusmods.com/skyrimspecialedition/mods/96886) | Situational — theme swaps without rebuilding packs |

**Dev action:** Keep a shortlist of Edit Scripts we may vendor or generate under `tools/xedit/` later (not yet). Golden path today still expects Mundusform’s own `.pas` emitter.

---

## Upstream / host companions

| Tool | Link | How it helps |
| --- | --- | --- |
| **Mundusform** (Nexus) | [Nexus 37348](https://www.nexusmods.com/skyrimspecialedition/mods/37348) | Prebuilt toolbench while `vendor/` is empty; wiki for generate/add-blocks |
| **Mundusform** (source) | [hefftv/Mundusform](https://github.com/hefftv/Mundusform) | GP-1.1 vendor target |
| **Undaunted** | [Nexus 35532](https://www.nexusmods.com/skyrimspecialedition/mods/35532) · [GitHub](https://github.com/kaosnyrb/Undaunted) | Reference **consumer** of rift/microdungeon cells; Papyrus/host patterns for Phase 4 sample quest |

---

## Runtime / reverse-engineering companions

| Tool | How it helps |
| --- | --- |
| **SKSE64** + **Address Library** | Load plugin; version-tolerant natives |
| **SSE Engine Fixes** | Stable playtests of generated cells |
| **Champollion** (`.pex` → `.psc`) | Inventory Mundusform Papyrus without guessing (GP-1.3) |

---

## CK authoring companions (situational)

| Tool | Link | When |
| --- | --- | --- |
| **FonixData lip-sync fix** | [Nexus 40971](https://www.nexusmods.com/skyrimspecialedition/mods/40971) | Voiced NPCs in CK |
| **FaceFXWrapper** | [Nukem9/FaceFXWrapper](https://github.com/Nukem9/FaceFXWrapper) | LIP generation outside/alongside CK |
| **Cathedral Assets Optimizer** | Nexus (search CAO) | Compress meshes/textures when shipping tile packs |

Not required for navmesh-only golden path.

---

## Suggested unblock order

```text
1. SE + CK + VC++2022 + CKPE + MO2(AppID 1946180)   ← toolbench
2. SSEEdit + Edit Scripts folder writable             ← bake
3. Mundusform Nexus binary OR vendor GP-1.1           ← generate in SE
4. Engine Fixes + playtest cell                       ← validate nav
5. Champollion / script inventory                     ← GP-1.3
6. Undaunted as optional host sample                  ← Phase 4 demo
```

---

## Gaps / still missing (research)

- Official “JSON layout → ESP” xEdit script for Dungeonform (we will author; study Mundusform `.pas` output).  
- Automated CK navmesh finalize (likely impossible without CK UI; document residual step — OQ-4).  
- Whether CKPE exposes any CLI hooks useful for CI (unknown — do not assume).

Update this file when a companion is adopted into `check-deps.ps1` or packaging.
