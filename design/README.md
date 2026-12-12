# Design artifacts

Index of design documents for Dungeonform. These are **planning and research** artifacts, not a guarantee of implemented behavior.

Dungeonform aims to be a Mundusform-inspired **CK authoring helper** for **seeded, baked** Skyrim tile dungeons (many static cells, limited runtime variance) — see [ADR 0005](../docs/decisions/0005-ck-authoring-helper-baked-variety.md).

Upstream inspiration: [Mundusform](https://github.com/hefftv/Mundusform) (MIT, © Bryn Stringer 2020).

## Generator

| Document | Topic |
|----------|--------|
| [generator/overview.md](generator/overview.md) | Seed, grammar, tile selection, backtracking, constraints |
| [generator/socket-system.md](generator/socket-system.md) | Exit/socket matching (N/E/S/W/Up/Down, tags, size classes) |
| [generator/difficulty-and-content.md](generator/difficulty-and-content.md) | Planned encounter / loot / lighting density hooks |

## Data & packs

| Document | Topic |
|----------|--------|
| [data/tile-pack-format.md](data/tile-pack-format.md) | How tile packs are packaged (JSON + form IDs + navmesh) |

## UX & authoring

| Document | Topic |
|----------|--------|
| [ux/author-workflow.md](ux/author-workflow.md) | Snapshot cell → sockets → pack → generate → SSEEdit/ESP |
| [authoring/batch-bake-pipeline.md](authoring/batch-bake-pipeline.md) | N seeds → N baked cells / SSEEdit batch design |
| [ux/runtime-variance.md](ux/runtime-variance.md) | Engine-safe enemy/loot/cell-pick variance |

## Diagrams

| Document | Topic |
|----------|--------|
| [diagrams/README.md](diagrams/README.md) | Mermaid / ASCII diagram conventions |
| [diagrams/generation-pipeline.md](diagrams/generation-pipeline.md) | Seed → ESP pipeline flowchart |

## Schemas & examples

Machine-readable drafts live under [`../schemas/`](../schemas/) and [`../examples/`](../examples/). Keep design prose and schemas in sync when either changes.
