# Design artifacts

Index of design documents for Dungeonform. These are **planning and research** artifacts, not a guarantee of implemented behavior.

Dungeonform aims to be a Mundusform-inspired tool for **fully procedural Skyrim tile dungeons**: seeded layout generation from authored tile packs, then export into game-consumable forms (ESP / cell data) via established modding tools.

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

## UX

| Document | Topic |
|----------|--------|
| [ux/author-workflow.md](ux/author-workflow.md) | Snapshot cell → sockets → pack → generate → SSEEdit/ESP |

## Diagrams

| Document | Topic |
|----------|--------|
| [diagrams/README.md](diagrams/README.md) | Mermaid / ASCII diagram conventions |
| [diagrams/generation-pipeline.md](diagrams/generation-pipeline.md) | Seed → ESP pipeline flowchart |

## Schemas & examples

Machine-readable drafts live under [`../schemas/`](../schemas/) and [`../examples/`](../examples/). Keep design prose and schemas in sync when either changes.
