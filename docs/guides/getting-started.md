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

> Full build recipe (toolset, solution, prebuilt DLL, known gaps): **[mundusform-build.md](mundusform-build.md)**.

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

## 3. Build / deploy Mundusform

See **[mundusform-build.md](mundusform-build.md)** for VS 2019 (`v142`), `Release|x64`, prebuilt 1.5.97 DLL, and MSBuild gaps.

Short version:

1. Prefer copying `vendor/Mundusform/datafiles/` into MO2 (prebuilt DLL) on SE 1.5.97.  
2. Or open `vendor/Mundusform/Mundusform.sln` in **VS 2019 C++**, build **Mundusform** `Release|x64`.  
3. Launch via SKSE; polish baked cells with **CKPE**.

## 4. Golden bake pipeline

Authoritative steps: **[golden-bake-pipeline.md](golden-bake-pipeline.md)** (in-game Capture → SSEEdit → CKPE; offline batch layouts via `tools/batch_generate_layouts.py`).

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

- Run Path A once on your machine and log it under `research/experiments/` (closes GP-1.4 evidence).  
- Batch offline layouts: `python tools/batch_generate_layouts.py --seeds 1-20 ...`  
- See [roadmap.md](../roadmap.md) and [STATUS.md](../management/STATUS.md).  
