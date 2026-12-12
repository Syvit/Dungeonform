# Mundusform SKSE build recipe (GP-1.2)

How to build the Mundusform plugin from the vendored tree at [`vendor/Mundusform`](../../vendor/Mundusform).

**Pinned commit:** `4f7b2fbd555ad16b93c3e751b1b811cecce5e8d7` (`v1 release`) — see [`vendor/README.md`](../../vendor/README.md).

## Quick path (no rebuild)

The submodule already ships a **prebuilt** plugin and Address Library blob for **Skyrim SE 1.5.97**:

| File | Role |
| --- | --- |
| `vendor/Mundusform/datafiles/SKSE/Plugins/Mundusform.dll` | SKSE plugin |
| `vendor/Mundusform/datafiles/SKSE/Plugins/version-1-5-97-0.bin` | Address Library (1.5.97) |
| `vendor/Mundusform/datafiles/Mundusform.esp` | Plugin ESP |
| `vendor/Mundusform/datafiles/Mundusform/` | Settings + Blocks JSON |
| `vendor/Mundusform/datafiles/Scripts/` | Compiled `.pex` |
| `vendor/Mundusform/datafiles/Source/Scripts/` | Papyrus source |

For authoring on **1.5.97**, copy `datafiles/*` into an MO2 mod (or game `Data`) and launch via SKSE. You do **not** need a local rebuild to run the golden bake pipeline ([golden-bake-pipeline.md](golden-bake-pipeline.md)).

> AE / 1.6.x runtimes need a rebuild against matching SKSE + Address Library. The vendored tree targets the SE-era SKSE drop bundled in-repo.

## Exact build inputs (from `.vcxproj` / `.sln`)

| Item | Value |
| --- | --- |
| Solution | `vendor/Mundusform/Mundusform.sln` |
| Plugin project | `Mundusform` → `Undaunted/Undaunted.vcxproj` (`ProjectName` = Mundusform) |
| Output type | Dynamic library (`.dll`) |
| Platform | **x64** (x86 configs remap to x64) |
| Configurations | `Debug` / `Release` — use **Release\|x64** for playtests |
| Platform toolset | **v142** (Visual Studio **2019**) |
| Solution format | Visual Studio Version **16** (`VisualStudioVersion = 16.0.30011.22`) |
| Bundled SKSE | In-tree `skse64/`, `skse64_common/`, `common/`, loaders, `xbyak/` |

Also in the solution (build as needed): `skse64_common`, `common_vc14`, `skse64`, loaders — the Mundusform DLL project links against that SKSE tree.

### Include directories (Release)

From `Undaunted.vcxproj` Release:

- `$(SolutionDir)` → `vendor/Mundusform/`
- `$(SolutionDir)\..` → parent of Mundusform (here: Dungeonform root)

Debug additionally references `$(SolutionDir)\..\common` and `$(ProjectDir)\..\skse64`. Prefer **Release\|x64** to avoid the odd `..\common` path when the solution lives under `vendor/Mundusform`.

## Recommended host tools

| Tool | Notes |
| --- | --- |
| Visual Studio **2019** (16.x) with **Desktop development with C++** | Matches `v142` |
| Or VS 2022 + install **v142** build tools / retarget carefully | Retargeting to v143 is untested — document if you change it |
| Windows 10/11 SDK | Whatever VS C++ workload installs |
| Git | `git submodule update --init --recursive` |

## Build steps

```powershell
cd G:\Dev\hefftv\Dungeonform   # or your clone
git submodule update --init --recursive

# Open in VS 2019:
#   vendor\Mundusform\Mundusform.sln
# Set configuration: Release | x64
# Build → Mundusform project (or entire solution)

# Or MSBuild (with VS 2019 C++ workload + v142):
msbuild vendor\Mundusform\Mundusform.sln `
  /t:Mundusform /p:Configuration=Release /p:Platform=x64
```

Copy build output DLL over `datafiles/SKSE/Plugins/Mundusform.dll` (or into your MO2 mod’s `SKSE/Plugins/`), then deploy `datafiles` as above.

## Known gaps (recorded 2026-12-12)

Attempted on this agent host:

```text
MSBuild 18.7.8 (VS Build Tools 18)
error MSB4019: Microsoft.Cpp.Default.props not found
(VCTargetsPath → ...\MSBuild\Microsoft\VC\v180\...)
```

**Cause:** Build Tools install has **MSBuild only** — no Visual C++ / `v142` toolset. A clean machine **with VS 2019 C++ (v142)** is required for a from-source DLL.

| Gap | Impact | Mitigation |
| --- | --- | --- |
| No v142 on some hosts | Cannot rebuild DLL | Use prebuilt `datafiles/SKSE/Plugins/Mundusform.dll` (1.5.97) |
| AE / 1.6 runtime | Prebuilt DLL may not load | Rebuild against matching SKSE; swap Address Library |
| Include path quirks (Debug) | Debug builds may fail under `vendor/` | Use Release\|x64 |
| `addrlib` / offsets | Runtime version sensitivity | Confirm against your SE build before shipping |

## Verification checklist

- [ ] `Mundusform.sln` opens without missing projects  
- [ ] Release\|x64 Mundusform project builds a DLL  
- [ ] DLL + ESP + `Mundusform/Blocks` + Scripts load under SKSE  
- [ ] `InitSystem` succeeds (no native bind errors in SKSE log)  
- [ ] Capture Area writes `Documents\My Games\Skyrim Special Edition\SKSE\UndauntedRift.pas`

## Related

- [getting-started.md](getting-started.md)  
- [mundusform-capability-inventory.md](../architecture/mundusform-capability-inventory.md)  
- [golden-bake-pipeline.md](golden-bake-pipeline.md)  
