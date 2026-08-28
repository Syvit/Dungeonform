# Nexus Mods publishing guide

How to cut a player/modder-facing zip for [Nexus Mods](https://www.nexusmods.com/skyrimspecialedition).

## Build

```powershell
.\tools\build-nexus-release.ps1
# or
.\tools\build-nexus-release.ps1 -Version 0.1.0-dev
```

Produces `dist/nexus/Dungeonform-<version>.zip` with FOMOD (`fomod/`) + `00 Core` Data payload.

End-user install steps: [`installation.md`](installation.md).

Details: [`packaging/nexus/README.md`](../../packaging/nexus/README.md).

## Upload

1. Create/update the Nexus mod page (category: **Modders Resources**).  
2. Paste [`packaging/nexus/NEXUS_DESCRIPTION.md`](../../packaging/nexus/NEXUS_DESCRIPTION.md).  
3. Soft-require **[CKPE 71371](https://www.nexusmods.com/skyrimspecialedition/mods/71371)** and SSEEdit; hard-require SKSE when the DLL is in the zip.  
4. Upload the zip as Main File; attach CHANGELOG notes.  

## Local install without Nexus

- FOMOD zip via MO2/Vortex, or  
- `.\tools\ck-install.ps1 -Target <MO2-mod-or-Data>`
