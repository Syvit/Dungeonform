# Nexus Mods publishing

How we package Dungeonform for **easy install** (MO2/Vortex FOMOD) and **Nexus uploads**.

## Quick path

```powershell
# From repo root — stages FOMOD + Data payload and writes a zip under dist/nexus/
.\tools\build-nexus-release.ps1
```

Outputs (example):

```
dist/nexus/Dungeonform-0.0.0-scaffold/
dist/nexus/Dungeonform-0.0.0-scaffold.zip
```

Upload the **`.zip`** as a Nexus Main File. Paste [`NEXUS_DESCRIPTION.md`](NEXUS_DESCRIPTION.md) into the Description tab. Set category to **Modders Resources** (and/or Utilities).

## What the zip contains

| Path in zip | Purpose |
| --- | --- |
| `fomod/info.xml` | Mod name, version, website |
| `fomod/ModuleConfig.xml` | Installer steps (core required; optional docs) |
| `00 Core/` | Data payload from `packaging/ck-data` (via `manifest.json`) |
| `10 Docs/` | Optional Nexus-facing docs snapshot |

ESP / `SKSE/Plugins/*.dll` are copied **only if present** under `packaging/ck-data/` (after GP-1.1 vendor + build). FOMOD still installs cleanly without them (scaffold / docs releases).

## Versioning

- Release version comes from root [`VERSION`](../../VERSION) (override with `-Version`).
- Sync `packaging/fomod/info.xml` `<Version>` when cutting a public upload (the build script can rewrite MachineVersion).
- Nexus file name: `Dungeonform-<version>.zip` (no spaces).

## Nexus page checklist

- [ ] Category: Modders Resources  
- [ ] Requirements: SKSE (when DLL ships), SSEEdit, **CKPE 71371**, CK  
- [ ] Soft requirements / related: Mundusform 37348, Undaunted 35532 (inspiration)  
- [ ] Description pasted from `NEXUS_DESCRIPTION.md`  
- [ ] Permissions: MIT + Mundusform attribution  
- [ ] Main file = FOMOD zip from `build-nexus-release.ps1`  
- [ ] Optional: images/banner via Nexus media (FOMOD header optional)  
- [ ] Tag “bugfix / update” notes from `CHANGELOG.md` Unreleased or dated section  

## Not packaged here

| Item | Why |
| --- | --- |
| CKPE | Must sit beside `CreationKit.exe`; users install [71371](https://www.nexusmods.com/skyrimspecialedition/mods/71371) themselves |
| Creation Kit / SSEEdit / SKSE | External tools |
| Python offline generator | Dev/CI; document on GitHub, not required for Data install |

## Related

- Data-only install without FOMOD: [`tools/ck-install.ps1`](../../tools/ck-install.ps1)  
- Dependency stack: [`docs/dependencies/creation-kit-stack.md`](../../docs/dependencies/creation-kit-stack.md)  
- Companion tools: [`docs/dependencies/companion-tools.md`](../../docs/dependencies/companion-tools.md)  
