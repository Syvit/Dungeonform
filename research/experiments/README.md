# Experiments

Reproducible trials for Dungeonform research. Each experiment is a markdown file `EXP-NNN-short-slug.md`.

## How to log an experiment

1. **Copy a template** (`EXP-001` / `EXP-002`) or clone the skeleton below into a new `EXP-NNN-*.md`.
2. **Fill Hypothesis / Method before running** — avoid post-hoc goals.
3. **Record environment:** OS, Skyrim/AE build, SKSE, xEdit, plugin commit hashes (Mundusform / Dungeonform), tileset IDs.
4. **Fix the seed** whenever determinism matters; write it in the log even if unused.
5. **Capture artifacts** outside git if large (screenshots, `.pas`, ESP). Link paths in the log; do not commit binaries unless small fixtures are agreed.
6. **Write Results + Decision** the same day: ship change / more research / abandon.
7. **Cross-link** from the relevant track file and from `../open-questions.md` if an unknown closed.

### Status values

`planned` → `running` → `done` | `blocked` | `abandoned`

### Skeleton

```markdown
# EXP-NNN — title

**Status:** planned
**Date:** YYYY-MM-DD
**Owner:**
**Related:** open-questions / track links

## Hypothesis
## Setup
## Method
## Metrics
## Results
## Artifacts
## Decision / next
```

## Index

| ID | Title | Status |
|----|-------|--------|
| [EXP-001](EXP-001-tile-socket-compat.md) | Tile socket compatibility rules | running (offline R0+R1 done) |
| [EXP-002](EXP-002-seeded-layout.md) | Seeded layout reproducibility | running (offline hashes done) |
