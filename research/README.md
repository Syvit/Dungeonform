# Dungeonform Research

Investigation notes for **fully procedural**, tile-based dungeon generation targeting Skyrim SE, extending [Mundusform](https://github.com/hefftv/Mundusform).

This tree is for durable findings, open questions, and experiment logs — not product docs. Prefer short, dated notes over essays.

## Research tracks

| Track | Path | Focus |
|-------|------|--------|
| Prior art — Mundusform | [`prior-art/mundusform.md`](prior-art/mundusform.md) | Capabilities, file map, gaps vs fully procedural |
| Prior art — Skyrim tools | [`prior-art/skyrim-dungeon-tools.md`](prior-art/skyrim-dungeon-tools.md) | CK, SSEEdit, Undaunted, SkyMP fit |
| Algorithms — layout | [`algorithms/layout-generation.md`](algorithms/layout-generation.md) | BSP, drunkard, graph, WFC, grammars |
| Algorithms — navmesh | [`algorithms/navmesh-stitching.md`](algorithms/navmesh-stitching.md) | Merging per-tile nav across exits |
| Constraints — engine | [`constraints/skyrim-engine.md`](constraints/skyrim-engine.md) | Cells, refs, lighting, pathing, rotation |
| Constraints — SkyMP | [`constraints/skymp.md`](constraints/skymp.md) | Multiplayer / SkyMP compatibility |
| Experiments | [`experiments/`](experiments/README.md) | Reproducible trials with seed + metrics |
| Bibliography | [`bibliography.md`](bibliography.md) | Annotated links |
| Open questions | [`open-questions.md`](open-questions.md) | Prioritized unknowns |

## How to contribute notes

1. **Pick a track file** (or add a new dated section in the closest one).
2. **Lead with facts**: cite repo paths, wiki pages, measured limits, or experiment IDs.
3. **Flag uncertainty** with one of:
   - `[UNKNOWN]` — not verified yet
   - `[SPECULATION]` — plausible but unproven
   - `[MEASURE]` — needs a controlled experiment
4. **Link experiments**: if a claim depends on a run, reference `EXP-NNN` under `experiments/`.
5. **Update** [`open-questions.md`](open-questions.md) when a question is answered or newly discovered; move answered items to a short “Resolved” subsection with a one-line answer + link.
6. **Do not** put secrets, personal save paths with PII, or large binary dumps here. Point at fixtures elsewhere.

### Note template (paste into a track file)

```markdown
## YYYY-MM-DD — short title

**Status:** fact | speculation | open
**Sources:** links / file paths / EXP-NNN

- Finding:
- Implication for Dungeonform:
- Next action:
```

## Working assumptions (project)

- Target: Skyrim Special Edition + SKSE plugin + Papyrus where needed; export path via SSEEdit scripts / esp editable in CK (Mundusform model).
- Generation model: authored **tiles/blocks** with sockets (entrances/exits), not freeform voxel worldgen.
- Success criteria for “fully procedural” (draft): seed → layout → placed refs → stitchable navmesh → exportable cell, with controllable size/topology and no manual block placement per run.
- SkyMP fit is a **constraint track**, not a hard blocker for first layout prototypes. See [`constraints/skymp.md`](constraints/skymp.md).

## Related inspiration (one-liners)

- Diablo / Warframe: socketed tiles + graph walk.
- Undaunted rifts: runtime procedural instances; Mundusform split from that tooling.
- WFC / BSP / graph grammars: candidate layout engines — see algorithms track.
