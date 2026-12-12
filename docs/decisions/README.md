# Architecture Decision Records

This folder holds **Architecture Decision Records (ADRs)** for Dungeonform: short, dated documents that capture a significant choice, its context, and consequences.

## Why ADRs

Dungeonform inherits behavior from Mundusform while aiming for fully procedural layouts and SkyMP-friendly determinism. ADRs keep “why we diverged” discoverable when the code eventually lands.

## Format

Each ADR is `NNNN-short-kebab-title.md` with:

1. **Status** — Proposed | Accepted | Superseded | Deprecated  
2. **Context** — forces and constraints  
3. **Decision** — what we chose  
4. **Consequences** — follow-on work and tradeoffs  

## Index

| ADR | Title | Status |
| --- | --- | --- |
| [0001](0001-fork-mundusform.md) | Base Dungeonform on Mundusform | Accepted |
| [0002](0002-tile-graph-generator.md) | Graph / WFC-style procedural layout | Accepted |
| [0003](0003-offline-generator-and-ck-packaging.md) | Offline generator CI + Data-manifest CK packaging | Accepted |
| [0004](0004-mundusform-block-format-and-upload.md) | Mundusform block JSON as runtime tile format; Blocks/ install path | Accepted |
| [0005](0005-ck-authoring-helper-baked-variety.md) | CK authoring helper + baked variety (limited runtime) | Accepted |
| [0006](0006-keep-mundusform-undaunted-names.md) | Keep Mundusform/Undaunted names through bake MVP | Accepted |

## Process

1. Copy the structure of an existing ADR.  
2. Number sequentially (`0003-…`).  
3. Link from this index.  
4. Prefer updating status over rewriting history; supersede with a new ADR when replacing a decision.  
