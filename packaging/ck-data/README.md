# Creation Kit / Data packaging

This tree is a **FOMOD-like loose `Data/` payload** for Dungeonform. Install it into:

- `Skyrim Special Edition\Data`, or
- an MO2 mod folder (recommended)

using [`tools/ck-install.ps1`](../tools/ck-install.ps1). Remove with [`tools/ck-uninstall.ps1`](../tools/ck-uninstall.ps1).

## Important

- Creation Kit does **not** run the procedural generator. Generation is offline (this repo) or in-game via SKSE; CK is for loading the ESP and polishing navmesh after SSEEdit bake.
- **No binary ESP/DLL is invented here.** After [GP-1.1](../docs/management/GOALPOSTS.md) vendors Mundusform, copy `datafiles/Mundusform.esp` (and built SKSE plugin) into `packaging/ck-data/` and flip those manifest entries to `required: true`.

## Layout

```
packaging/ck-data/
  README.md                 → Data/Dungeonform/README.md
  Mundusform/Settings.json  → Data/Mundusform/Settings.json
  Dungeonform/layouts/      → Data/Dungeonform/layouts/
  Mundusform.esp            → (optional, after vendor)
  SKSE/Plugins/*.dll        → (optional, after build)
```

See [`manifest.json`](manifest.json) for the authoritative file list.

## Nexus / FOMOD releases

- FOMOD metadata: [`fomod/`](fomod/)
- Nexus description + upload notes: [`nexus/`](nexus/)
- Build zip: `.\tools\build-nexus-release.ps1` → `dist/nexus/Dungeonform-<version>.zip`
- Guide: [`docs/guides/nexus-publishing.md`](../docs/guides/nexus-publishing.md)
- Install guide: [`docs/guides/installation.md`](../docs/guides/installation.md)
