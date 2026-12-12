# Golden bake pipeline (GP-1.4)

End-to-end path for Dungeonform’s **CK authoring helper**: seeded generate → bake → CKPE polish → packaging. Aligns with [ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md).

```mermaid
flowchart LR
  A[Seed + Blocks] --> B[Generate in SE]
  B --> C[CaptureArea to UndauntedRift.pas]
  C --> D[SSEEdit apply to ESP]
  D --> E[CKPE navmesh polish]
  E --> F[Package baked cell]
```

---

## Prerequisites

- Skyrim SE **1.5.97** (matches vendored Address Library) **or** a rebuilt DLL for your runtime — [mundusform-build.md](mundusform-build.md)
- SKSE64 matching that runtime  
- SSEEdit  
- Creation Kit + **CKPE** (Steam AppID **1946180** in MO2)  
- Mundusform Data from `vendor/Mundusform/datafiles/` (or Nexus Mundusform)

Install Data into an MO2 mod folder (recommended).

---

## Path A — Mundusform in-game bake (authoritative for ESP)

Follow upstream wiki: [Generating a Dungeon](https://github.com/kaosnyrb/Mundusform/wiki/Generating-a-Dungeon).

1. **Deploy** `vendor/Mundusform/datafiles/` → MO2 mod / `Data`.  
2. Launch Skyrim via **SKSE**.  
3. Confirm plugin load (`Mundusform.dll` in SKSE log).  
4. Outside (e.g. Whiterun), use the Mundusform **toolbench** flow: init system, spawn rift at the pillar / start ref.  
5. Wait for place + rotate/translate to finish.  
6. Use **Capture Area** power → writes:

   ```text
   Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas
   ```

7. Copy `UndauntedRift.pas` into SSEEdit **Edit Scripts**.  
8. Apply the script to your target **CELL** / plugin; save ESP.  
9. Open ESP in **Creation Kit via CKPE**; make a tiny navmesh edit; save; optimize.  
10. Ship the ESP (and any masters) in a packaging mod — this is one **baked** dungeon.

Repeat with different config / RNG for variety. For batch seeds, prefer Path B for layout rehearsal, then Path A (or future headless bake) for ESP production.

### Record a successful run

When you complete Path A once, add a short note under [research/experiments/](../../research/experiments/) (date, SE version, seed/config, ESP name, any CKPE issues). That closes the “successful run” evidence for GP-1.4.

---

## Path B — Offline layout dry-run (no Skyrim)

Use for CI and layout experiments. Produces **layout JSON**, not an ESP.

```powershell
cd <Dungeonform-root>
python -m pip install -r requirements-dev.txt
$env:PYTHONPATH = "tools"

# Single seed
python -m dungeonform_gen `
  --request examples/requests/sample-dungeon-request.json `
  --pack examples/tiles `
  --out out/layout.json --pretty

# Batch seeds (authoring helper preview)
python tools/batch_generate_layouts.py `
  --request examples/requests/sample-dungeon-request.json `
  --pack examples/tiles `
  --seeds 1,2,3,10,42 `
  --out-dir out/layouts
```

Pytest already covers determinism/reachability. Offline tiles use `schemas/tile.schema.json` — **not** Mundusform `Blocks/` array JSON until a converter exists ([ADR 0004](../decisions/0004-mundusform-block-format-and-upload.md)).

---

## Path C — Batch baked variety (target tooling)

Full design: [`design/authoring/batch-bake-pipeline.md`](../../design/authoring/batch-bake-pipeline.md).

| Stage | Status |
| --- | --- |
| Batch offline layouts | **Available** — `tools/batch_generate_layouts.py` |
| Blocks socket lint (R0) | **Available** — `tools/analyze_mundusform_sockets.py` |
| Batch Mundusform SpawnRift + Capture | **Manual** (needs SE) |
| Scripted SSEEdit apply | **Stub** — `tools/xedit/README.md` |
| CKPE navmesh batch | Light per-cell polish expected |

Until SE returns, use offline batch + socket lint; track bake index when captures exist.

---

## Troubleshooting

| Issue | Fix |
| --- | --- |
| DLL fails on AE | Rebuild / wrong Address Library — see build guide |
| Empty or bad `.pas` | Capture only after spawn finished; check form filters in `CaptureArea` |
| CK crash on cell | Use CKPE; shorten MO2 paths; AppID 1946180 |
| Blocks not found | Flat `Data/Mundusform/Blocks/*.json` only |

---

## Related

- [mundusform-capability-inventory.md](../architecture/mundusform-capability-inventory.md)  
- [creation-kit-integration.md](creation-kit-integration.md)  
- [installation.md](installation.md)  
