# SKSE golden path (manual / gated)

In-game generation still requires Mundusform vendor + SKSE build ([GP-1.1](../../docs/management/GOALPOSTS.md), [GP-1.4](../../docs/management/GOALPOSTS.md)).

## Enable automated stub

```powershell
$env:DUNGEONFORM_RUN_SKSE = "1"
$env:DUNGEONFORM_SKYRIM_ROOT = "C:\Path\To\Skyrim Special Edition"
pytest tests/integration/test_skse_golden_path.py -v
```

## Manual checklist (Mundusform wiki)

1. Install Data payload (`tools/ck-install.ps1`) including ESP/DLL when available.
2. Launch via `skse64_loader`.
3. Toolbench outside Whiterun → Capture Area → pillar spawn.
4. Capture → `Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas`.
5. SSEEdit → apply script → save ESP.
6. Creation Kit → small navmesh edit → save → optimize.

See [creation-kit-integration.md](../../docs/guides/creation-kit-integration.md).
