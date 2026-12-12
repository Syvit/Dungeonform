# Batch bake pipeline (design)

How to produce **N seeded baked cells** for packaging mods without SE for the design/offline stages. In-game Capture remains required until a headless bake exists ([ADR 0005](../../docs/decisions/0005-ck-authoring-helper-baked-variety.md)).

**Status:** design — implementable pieces marked.

---

## Goal

```text
seeds[] + Blocks + profile  →  N× CELL (or N× ESP)  →  FOMOD / MO2 pack
```

Player mods ship **static** cells. Optional light runtime variance is separate ([runtime-variance.md](runtime-variance.md)).

---

## Stages

| # | Stage | Needs SE? | Status |
| --- | --- | --- | --- |
| 1 | Batch layout IR (offline object tiles) | No | **Done** — `tools/batch_generate_layouts.py` |
| 2 | Mundusform socket / coverage lint on `Blocks/` | No | **Partial** — `tools/analyze_mundusform_sockets.py` |
| 3 | Seeded generate + Capture → `.pas` | **Yes** | Manual Path A ([golden-bake-pipeline.md](../../docs/guides/golden-bake-pipeline.md)) |
| 4 | Apply `.pas` in SSEEdit to CELL | No (xEdit only) | **Started** — `tools/xedit/patch_pas_use_selected_cell.py` (needs real Capture `.pas`) |
| 5 | CKPE navmesh polish | CK only | Per-cell light touch; batch TBD |
| 6 | Package many ESPs / cells into FOMOD | No | Extend `build-nexus-release.ps1` profiles |

---

## Proposed SSEEdit batch apply (stage 4)

Mundusform `CaptureArea` emits a **Process(e)** script that expects the selected record to be a `CELL`, then creates refs + nav chunk into that cell ([LocationUtils.cpp](../../vendor/Mundusform/Undaunted/LocationUtils.cpp)).

### v1 workflow (human-assisted)

1. For each seed: run SE Path A → copy `UndauntedRift.pas` to `out/pas/seed-<n>.pas`.  
2. In a master ESP, pre-create empty interior cells `DFDungeon_Seed_<n>`.  
3. SSEEdit: select cell → apply matching `.pas` → save.  
4. CKPE polish navmesh; mark cell “baked ok” in `out/bake-index.json`.

### v2 workflow (scripted)

`tools/xedit/DungeonformApplyBake.pas` (to write):

- Inputs: target plugin path, cell EditorID, path to bake `.pas` body or merged unit.  
- Or: CLI driving xEdit via `-script` if the installed SSEEdit build supports it (verify per version — OQ-12 / BL-24).

> Speculative: some xEdit versions allow `-autoload` + script; treat as research before promising CI bake.

### Index file (authoring)

```json
{
  "profile": "dwemer-small",
  "mundusformCommit": "4f7b2fb",
  "entries": [
    {
      "seed": 1,
      "cellEditorId": "DFDungeon_Seed_1",
      "pas": "out/pas/seed-1.pas",
      "esp": "Dungeonform_Bake_01.esp",
      "status": "captured|applied|ck-polished|shipped"
    }
  ]
}
```

Offline layout hashes from `batch_generate_layouts.py` can live alongside as **preview** until Mundusform IR parity exists.

---

## Packaging shape for “100s of dungeons”

Prefer **one ESP with many interior cells** (or a few ESPs split by theme) over 100 separate Nexus files:

| Approach | Pros | Cons |
| --- | --- | --- |
| Single ESP, many CELLs | One load-order slot | Large plugin; CK harder |
| ESP per theme pack (e.g. 20 cells) | Manageable | More FOMOD options |
| ESP per dungeon | Maximum isolation | Terrible for players |

**Default recommendation:** theme packs of ~20–50 baked cells + quest/door random pick among EditorIDs (light runtime — see runtime-variance).

---

## What to build next (no SE)

1. Keep improving offline batch + socket lint.  
2. Draft `tools/xedit/README.md` + empty script stub documenting apply contract.  
3. When SE returns: capture 3 seeds → fill `bake-index.json` → close GP-1.4.  
4. Then automate copy of `.pas` → Edit Scripts and document click-path until CLI works.

---

## Related

- BL-44, BL-24 in [BACKLOG.md](../../docs/management/BACKLOG.md)  
- [golden-bake-pipeline.md](../../docs/guides/golden-bake-pipeline.md)  
