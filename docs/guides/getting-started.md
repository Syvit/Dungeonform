# Guide: Getting started (developers)

This repo ([Dungeonform](https://github.com/Syvit/Dungeonform)) is in **Phase 1 — ingest Mundusform**. Mundusform lives at [`vendor/Mundusform`](../../vendor/Mundusform) (submodule). Product target: seeded **CK authoring helper** → baked ESP variety ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)).

## Prerequisites (expected)

| Tool | Notes |
| --- | --- |
| Git | Clone Dungeonform + Mundusform reference |
| Visual Studio | Mundusform uses `.sln` / SKSE C++ projects (**exact VS year TBD on ingest**) |
| SKSE64 matching your SE/AE runtime | Mundusform historically targeted SE-era SKSE; **verify** against the fork you build |
| Skyrim Special Edition + Creation Kit (Steam **1946180**) | Runtime testing + navmesh polish |
| **[CKPE](https://www.nexusmods.com/skyrimspecialedition/mods/71371)** | **Required** for CK sessions — extract next to `CreationKit.exe` |
| VC++ 2022 x64 redistributable | Required by CKPE |
| SSEEdit | Apply generated `.pas` scripts |
| MO2 (recommended) | Data isolation; CK AppID override `1946180` |
| Papyrus compiler | When editing scripts under `datafiles` |
| Python 3.10+ | Offline generator + pytest |

Companion survey: [companion-tools.md](../dependencies/companion-tools.md). Probe: `.\tools\check-deps.ps1`.

End-user install (Nexus FOMOD, CKPE, verify): [installation.md](installation.md).

> Build steps below are **placeholders**. Do not treat them as verified CI for Dungeonform until Phase 1 records a working recipe.

## 1. Clone Dungeonform (with Mundusform submodule)

```bash
git clone --recurse-submodules https://github.com/Syvit/Dungeonform.git
cd Dungeonform
# If you already cloned without submodules:
git submodule update --init --recursive
```

Read [docs/README.md](../README.md), [vision.md](../vision.md), and [roadmap.md](../roadmap.md).

## 2. Mundusform tree (vendored)

Primary tree: [`vendor/Mundusform`](../../vendor/Mundusform) (pin in [`vendor/README.md`](../../vendor/README.md)). Optional sibling clone only if you need a second working copy.

| Path | Contents |
| --- | --- |
| `vendor/Mundusform/Undaunted/` | Plugin logic (`BlockLibary`, `RiftManager`, navmesh tool, …) |
| `vendor/Mundusform/datafiles/` | ESP / scripts / JSON payloads |
| `vendor/Mundusform/datafiles/Mundusform/Blocks/` | Sample Dwemer / Snow Elf block JSON |
| `vendor/Mundusform/docs/MundusBlockGuide` | Short authoring rules |
| `vendor/Mundusform/Mundusform.sln` / `skse64.sln` | VS solutions |
| `vendor/Mundusform/License` | MIT © 2020 Bryn Stringer — preserve |

## 3. Build notes (placeholders)

Record the real commands in this section during Phase 1. Until then, use this checklist:

1. Open `vendor/Mundusform/Mundusform.sln` (or `skse64.sln`) in Visual Studio.  
2. Select the configuration/platform matching your SKSE tree (often `x64` Release-like).  
3. Ensure include/lib paths for SKSE and Skyrim common headers match your local SKSE source drop.  
4. Build the plugin project that produces the SKSE DLL used by Mundusform/Undaunted naming.  
5. Copy outputs + `datafiles` into the Skyrim `Data` folder (or a MO2 mod directory), or use `.\tools\ck-install.ps1`.  
6. Launch via `skse64_loader` and confirm the toolbench / capture power loads.  
7. For CK polish after bake: launch Creation Kit via **CKPE** (`ckpe_loader.exe`).

**Known uncertainties to resolve on ingest:**

- SE vs AE / 1.5.97 vs newer runtime offsets (`Undaunted/addrlib`)  
- Whether hefftv fork already contains SkyMP-related hooks  
- Papyrus script compile order and quest startup  

## 4. Exercise the inherited offline pipeline

From the [Generating a Dungeon](https://github.com/kaosnyrb/Mundusform/wiki/Generating-a-Dungeon) wiki:

1. Toolbench outside Whiterun; take Capture Area power.  
2. Spawn dungeon via pillar; wait for rotate/translate.  
3. Capture → `UndauntedRift.pas` under Documents\\My Games\\Skyrim Special Edition\\SKSE\\.  
4. Copy into SSEEdit Edit Scripts; apply to a cell; save ESP.  
5. CK: tiny navmesh edit → save → optimize.

Use this as the **behavioral golden path** before changing the generator.

## 5. Map code to docs

When reading Mundusform sources, keep this cheatsheet:

| Concept | Location (Mundusform) | Doc |
| --- | --- | --- |
| `Block` / library | `Undaunted/BlockLibary.*` | [tile-model.md](../architecture/tile-model.md) |
| Build entry | `Undaunted/RiftManager.*` (`BuildRift`) | [pipeline.md](../architecture/pipeline.md) |
| Nav authoring | `Undaunted/NavMeshTool.*` | [block-authoring.md](block-authoring.md) |
| Forms | `Undaunted/FormRefList.*` | [json-schema.md](../api/json-schema.md) |

## 6. Contribution expectations (Dungeonform)

- Prefer ADRs for generator/API changes ([decisions/](../decisions/README.md)).  
- Mark new code paths as replacing or wrapping `BuildRift`, don’t silently fork behavior.  
- Keep MIT attribution.  
- No binary assets in docs PRs; keep samples textual.

## Next steps

- Phase 1: vendor or subtree Mundusform sources into this repo with a recorded build.  
- Phase 2: implement seedable graph generator behind a stable API.  
- See [roadmap.md](../roadmap.md).  
