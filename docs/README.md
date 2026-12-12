# Dungeonform Documentation

Dungeonform is a Skyrim Special Edition / SKSE project aimed at **fully procedural tile-based dungeon generation**, building on concepts and code from [Mundusform](https://github.com/hefftv/Mundusform) (fork of [kaosnyrb/Mundusform](https://github.com/kaosnyrb/Mundusform)).

This repo is past **Phase 0 scaffold** and entering **Phase 1 (ingest Mundusform)**: documentation, research, design drafts, schemas/examples, and a goalpost-driven management system are in place. There is **no working SKSE plugin** vendored yet. See [roadmap.md](roadmap.md) and [management/STATUS.md](management/STATUS.md). Where behavior already exists in Mundusform, docs mark it as **inherited**. Where Dungeonform extends or redesigns it, docs mark it as **planned**.

## Quick links

| Doc | Purpose |
| --- | --- |
| [vision.md](vision.md) | Product vision and relationship to Mundusform / Undaunted / SkyMP |
| [roadmap.md](roadmap.md) | Phased delivery plan (synced to goalposts) |
| [management/](management/README.md) | **Goalposts, STATUS, PLAN, TODO, backlog, milestones** |
| [architecture/overview.md](architecture/overview.md) | System components |
| [architecture/pipeline.md](architecture/pipeline.md) | Seed → layout → tiles → navmesh → export/spawn |
| [architecture/tile-model.md](architecture/tile-model.md) | Block / tile data model |
| [guides/getting-started.md](guides/getting-started.md) | Clone + submodule, build notes |
| [guides/mundusform-build.md](guides/mundusform-build.md) | **GP-1.2** SKSE build recipe + prebuilt 1.5.97 path |
| [guides/golden-bake-pipeline.md](guides/golden-bake-pipeline.md) | **GP-1.4** generate → `.pas` → SSEEdit → CKPE |
| [architecture/mundusform-capability-inventory.md](architecture/mundusform-capability-inventory.md) | **GP-1.3** natives, JSON paths, modules |
| [../tools/xedit/README.md](../tools/xedit/README.md) | SSEEdit selected-cell bake patch (BL-44) |
| [../tools/mundusform_convert.py](../tools/mundusform_convert.py) | Mundusform Blocks → object-schema tiles (BL-01) |
| [guides/installation.md](guides/installation.md) | **Install guide** — MO2, CKPE, verify, uninstall |
| [guides/testing.md](guides/testing.md) | Pytest, offline generate, env vars |
| [guides/creation-kit-integration.md](guides/creation-kit-integration.md) | CK/Data install, bake pipeline |
| [guides/nexus-publishing.md](guides/nexus-publishing.md) | FOMOD zip + Nexus upload steps |
| [dependencies/creation-kit-stack.md](dependencies/creation-kit-stack.md) | SE/CK/**CKPE**/SSEEdit dependencies (CKPE required) |
| [dependencies/companion-tools.md](dependencies/companion-tools.md) | Companion mods/scripts that unblock bake→CK |
| [guides/block-authoring.md](guides/block-authoring.md) | Authoring tiles + installing blocks in `Mundusform/Blocks/` |
| [guides/procedural-generation.md](guides/procedural-generation.md) | How the generator is intended to work |
| [api/papyrus.md](api/papyrus.md) | Planned Papyrus API |
| [api/json-schema.md](api/json-schema.md) | Tile / block JSON documentation |
| [decisions/](decisions/README.md) | Architecture Decision Records (ADRs) |

## Related trees

| Path | Role |
| --- | --- |
| [`management/`](management/README.md) | Execution management: goalposts, TODO, plan, risks |
| [`../design/`](../design/) | Generator / socket / pack design drafts |
| [`../research/`](../research/) | Prior art, algorithms, constraints, experiments |
| [`../schemas/`](../schemas/) | Machine-readable tile and request schemas |
| [`../examples/`](../examples/) | Sample tiles and dungeon requests |

## Legend used in these docs

- **Inherited (Mundusform)** — exists today in Mundusform (`Undaunted/` plugin sources, JSON blocks, SSEEdit export flow).
- **Planned (Dungeonform)** — target behavior for this project; not present in this empty repo yet.
- **Reference only** — upstream wiki / Nexus tooling notes; verify against source when ingesting code.

## Upstream references

- Mundusform (hefftv / SkyMP-oriented fork): https://github.com/hefftv/Mundusform
- Mundusform (original): https://github.com/kaosnyrb/Mundusform
- Wiki — generating: https://github.com/kaosnyrb/Mundusform/wiki/Generating-a-Dungeon
- Wiki — adding blocks: https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks
- Undaunted (runtime / bounty context): https://github.com/kaosnyrb/Undaunted
- License: MIT, © 2020 Bryn Stringer (preserve on ingest)

## Suggested reading order

1. [vision.md](vision.md) — why this project exists  
2. [management/STATUS.md](management/STATUS.md) + [management/GOALPOSTS.md](management/GOALPOSTS.md) — where we are and pass/fail targets  
3. [guides/installation.md](guides/installation.md) — install Dungeonform + CKPE  
4. [decisions/0001-fork-mundusform.md](decisions/0001-fork-mundusform.md) — why we base on Mundusform  
5. [architecture/overview.md](architecture/overview.md) + [pipeline.md](architecture/pipeline.md)  
6. [architecture/tile-model.md](architecture/tile-model.md) + [api/json-schema.md](api/json-schema.md)  
7. [guides/block-authoring.md](guides/block-authoring.md)  
8. [decisions/0002-tile-graph-generator.md](decisions/0002-tile-graph-generator.md) + [guides/procedural-generation.md](guides/procedural-generation.md)  
9. [management/TODO.md](management/TODO.md) / [roadmap.md](roadmap.md) — what to build next  
