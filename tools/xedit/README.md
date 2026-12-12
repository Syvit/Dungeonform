# tools/xedit

SSEEdit / xEdit helpers for Dungeonform **batch bake** (BL-44).

## Files

| File | Role |
| --- | --- |
| [`DungeonformApplyBake.pas`](DungeonformApplyBake.pas) | Stub script: reminds authors to use a patched Capture `.pas` |
| [`patch_pas_use_selected_cell.py`](patch_pas_use_selected_cell.py) | Rewrites Mundusform `createRecord(...)` → `cell := e` |

## Why patch?

Stock Mundusform `CaptureArea` always emits:

```pascal
cell := createRecord(GetFile(e), 'CELL');
```

That **creates a new CELL**. For baked variety packs we pre-create cells (`DFDungeon_Seed_1`, …) and want refs applied **into the selected cell**.

## Workflow (when you have a Capture)

```powershell
# After SE Capture Area:
python tools/xedit/patch_pas_use_selected_cell.py `
  "$env:USERPROFILE\Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas" `
  --also-edid DFDungeon_Seed_1

# Copy UndauntedRift_SelectedCell.pas into SSEEdit Edit Scripts
# Select DFDungeon_Seed_1 CELL → Apply script → Save → CKPE polish
```

See [batch-bake-pipeline.md](../../design/authoring/batch-bake-pipeline.md).

## Status

- Patcher: **tested** with synthetic `.pas` fixtures (pytest).  
- End-to-end apply: **blocked** until a real Capture `.pas` exists from SE (GP-1.4).

Do not commit large captured `.pas` / `.esp` binaries here.
