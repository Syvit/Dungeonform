# Creation Kit integration

Dungeonform’s product target is a **CK authoring helper** that batch-bakes many **seeded** dungeons into ESP cells ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)). Creation Kit itself does not run the procedural stitcher: generation + bake happen in the toolbench (offline CLI and/or Mundusform SKSE capture → SSEEdit `.pas`); **CK + CKPE polish navmesh** and save. Players get **baked variety**, not full runtime PlaceAtMe regen.

```mermaid
flowchart LR
  Offline["Offline gen / SKSE"] --> Pas["SSEEdit .pas or layout"]
  Pas --> ESP["ESP in Data"]
  ESP --> CK["Creation Kit"]
  CK --> Nav["Navmesh touch-save"]
```

## Seamless install / uninstall

Full step-by-step: **[installation.md](installation.md)** (Nexus FOMOD, CKPE, verify, uninstall).

Prefer an **MO2 mod folder** as `-Target` so game `Data` stays clean.

```powershell
# Dry-run
.\tools\ck-install.ps1 -Target "C:\MO2\mods\Dungeonform" -DryRun

# Install
.\tools\ck-install.ps1 -Target "C:\MO2\mods\Dungeonform"

# Uninstall (stamp-based; only removes listed files)
.\tools\ck-uninstall.ps1 -Target "C:\MO2\mods\Dungeonform"
```

Or point `-Target` at `...\Skyrim Special Edition\Data`.

Stamp file: `.dungeonform-install.json` in the target root. Uninstall **refuses** to run without it (will not wipe arbitrary Data).

Manifest: [`packaging/manifest.json`](../../packaging/manifest.json). Payload: [`packaging/ck-data/`](../../packaging/ck-data/).

Until Mundusform is vendored ([GP-1.1](../management/GOALPOSTS.md)), optional ESP/DLL entries are skipped; required fixtures (README, Settings.json, layouts folder) still install.

## Authoring workflow (target)

1. **Check deps** — `.\tools\check-deps.ps1` ([dependency stack](../dependencies/creation-kit-stack.md)).
2. **Install** payload for CK/SE.
3. **Generate**
   - Offline: `python -m dungeonform_gen ...` → drop JSON under `Dungeonform/layouts/` (sidecar; not yet auto-imported to ESP).
   - In-game (after vendor): Mundusform pillar → Capture → `UndauntedRift.pas`.
4. **SSEEdit** — apply `.pas` to a cell; save ESP.
5. **Creation Kit** — enable multi-master; load ESP; small navmesh edit; save; optimize.
6. **Uninstall** when finished testing, or leave MO2 mod disabled.

## CK configuration

In `CreationKit.ini` (or CKPE-managed settings):

```ini
[General]
bAllowMultipleMasterLoads=1
```

### CKPE (required)

Install **[Creation Kit Platform Extended](https://www.nexusmods.com/skyrimspecialedition/mods/71371)** into the **game root** (same folder as `CreationKit.exe`). Launch via `ckpe_loader.exe`. This is separate from `ck-install.ps1` (Data payload only).

**MO2:** edit the CK/CKPE executable → enable **Overwrite Steam AppID** → `1946180`.

Full stack + companions: [`docs/dependencies/creation-kit-stack.md`](../dependencies/creation-kit-stack.md), [`companion-tools.md`](../dependencies/companion-tools.md).

CK only reads the game **Data** tree (MO2 must VFS-map correctly; keep paths short — [CKPE FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended/wiki/CKPE-FAQ)).

## Related

- [testing.md](testing.md)
- [creation-kit-stack.md](../dependencies/creation-kit-stack.md)
- [getting-started.md](getting-started.md)
