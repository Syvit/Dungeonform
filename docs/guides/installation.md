# Installation guide

This guide walks you through installing Dungeonform for Skyrim SE modding.

**Heads up:** We're still on an early scaffold release (`0.0.0-scaffold`). Right now the download gives you settings files, a readme, and a folder for layout data. The actual ESP and SKSE plugin will show up in the zip once we finish pulling in Mundusform ([GP-1.1](../management/GOALPOSTS.md)). Until then, think of it as a starter kit for modders, plus an offline layout tool on GitHub.

---

## Three things to install (don't mix them up)

Dungeonform isn't one single install. There are three parts:

**1. The Dungeonform mod files (this download)**  
Settings, a layouts folder, and later the ESP + SKSE plugin. Put these in an MO2 mod folder or in `Skyrim Special Edition\Data`.

**2. CKPE (you need this for Creation Kit work)**  
A patch that makes the Creation Kit stable enough to use. Install it in your **game folder**, next to `CreationKit.exe`. Get it here: [Nexus 71371](https://www.nexusmods.com/skyrimspecialedition/mods/71371). It is **not** included in the Dungeonform zip.

**3. Dev tools (optional)**  
If you want to experiment with layouts without running Skyrim, clone this repo and use the Python generator. You don't need this just to install the mod from Nexus.

The Creation Kit does not generate dungeons for you. You generate layouts elsewhere, bake them with SSEEdit, then open the ESP in CK to fix navmesh. See [creation-kit-integration.md](creation-kit-integration.md) for that workflow.

---

## What you need first

Install these before the Dungeonform mod files.

**You'll need these for modding:**

- [Skyrim Special Edition](https://store.steampowered.com/app/489830/) — same version as your Creation Kit (1.5 or 1.6)
- [Creation Kit](https://store.steampowered.com/app/1946180/) — Steam AppID **1946180**
- [CKPE](https://www.nexusmods.com/skyrimspecialedition/mods/71371) — goes next to `CreationKit.exe`; run `ckpe_loader.exe`
- [Microsoft VC++ 2022 x64](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) — CKPE needs this
- [SSEEdit](https://www.nexusmods.com/skyrimspecialedition/mods/164) — turns bake scripts into ESP changes

**You'll also need these once the SKSE plugin is included:**

- [SKSE64](https://skse.silverlock.org/) — match your game version
- [Address Library](https://www.nexusmods.com/skyrimspecialedition/mods/32444) — most SKSE plugins need it

**Nice to have:**

- [Mod Organizer 2](https://www.nexusmods.com/skyrimspecialedition/mods/6194) — keeps mods in separate folders (see MO2 setup below)
- [SSE Engine Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/17230) — fewer crashes when playtesting

More detail: [creation-kit-stack.md](../dependencies/creation-kit-stack.md) and [companion-tools.md](../dependencies/companion-tools.md).

---

## Step 1 — Install CKPE (once per game)

CKPE does not come with Dungeonform. Do this first if you haven't already.

1. Download [Creation Kit Platform Extended](https://www.nexusmods.com/skyrimspecialedition/mods/71371). Pick AVX2 or noAVX2 based on your CPU (the CKPE readme explains which).
2. If you still have old **SSE Creation Kit Fixes** DLLs, remove them.
3. Extract the files so `ckpe_loader.exe` sits in the same folder as `CreationKit.exe` (your Skyrim SE game folder).
4. Open `CreationKit.ini` and add or confirm:

```ini
[General]
bAllowMultipleMasterLoads=1
```

5. **Using MO2?** Edit your Creation Kit (or CKPE) executable in MO2. Turn on **Overwrite Steam AppID** and set it to **1946180**.

---

## Step 2 — Install the Dungeonform mod

Pick one method below.

### Option A — Nexus, MO2, or Vortex (easiest)

1. Download the latest FOMOD zip from Nexus. (Maintainers can build one locally — see Option C.)
2. Install it with MO2 or Vortex like any other mod.
3. When the installer asks:
   - **Dungeonform core** — required. This installs the main files (`00 Core`).
   - **Docs snapshot** — optional. Copies reference docs into `Data/Dungeonform/docs`.
4. Enable the mod. Low priority in your load order is fine until an ESP exists.

### Option B — Install script (if you cloned the repo)

Open PowerShell in the repo folder:

```powershell
# See what would be copied (no changes yet)
.\tools\ck-install.ps1 -Target "D:\MO2\mods\Dungeonform" -DryRun

# Install into an MO2 mod folder (recommended)
.\tools\ck-install.ps1 -Target "D:\MO2\mods\Dungeonform"

# Or install straight into game Data (MO2 is still better)
.\tools\ck-install.ps1 -Target "C:\Program Files (x86)\Steam\steamapps\common\Skyrim Special Edition\Data"
```

The script creates a small file (`.dungeonform-install.json`) in that folder. That file is what makes uninstall safe later.

### Option C — Build the zip yourself (for maintainers)

```powershell
git clone https://github.com/Syvit/Dungeonform.git
cd Dungeonform
.\tools\build-nexus-release.ps1
# Output: dist/nexus/Dungeonform-<version>.zip
```

See [nexus-publishing.md](nexus-publishing.md) for upload steps.

### Option D — Copy files by hand (not recommended)

Copy everything listed in [`packaging/manifest.json`](../../packaging/manifest.json) from [`packaging/ck-data/`](../../packaging/ck-data/) into your mod folder. Keep the folder structure the same (e.g. `Mundusform/Settings.json`, `Dungeonform/layouts/`). Options A–C are easier and make uninstall straightforward.

---

## Step 3 — Check that it worked

### Run the dependency checker (repo clone)

If you have the repo, you can check that paths and tools look right:

```powershell
$env:DUNGEONFORM_SKYRIM_ROOT = "C:\Path\To\Skyrim Special Edition"
$env:DUNGEONFORM_SKYRIM_DATA  = "D:\MO2\mods\Dungeonform"
$env:DUNGEONFORM_SSEEDIT     = "C:\Path\To\SSEEdit.exe"
.\tools\check-deps.ps1
```

You want to see `[OK][REQ]` for the tools you set up. Fix anything marked missing before you spend time in CK.

### Look at your mod folder

On the current scaffold release, you should see something like:

```
Dungeonform/
  README.md
  layouts/
    .gitkeep          (or layout JSON you added)
Mundusform/
  Settings.json
.dungeonform-install.json   (only if you used ck-install.ps1)
```

After we ship the full plugin ([GP-1.1](../management/GOALPOSTS.md)), you'll also get:

```
Mundusform.esp
SKSE/Plugins/Mundusform.dll   (exact name may change)
```

### In-game check (when ESP + DLL exist)

1. Start Skyrim through **SKSE** (`skse64_loader.exe`).
2. Check that the plugin loads — no errors in the SKSE log for the Dungeonform/Mundusform DLL.
3. Follow the generate → capture → SSEEdit flow in [creation-kit-integration.md](creation-kit-integration.md).

---

## Step 4 — Uninstall

**MO2 or Vortex:** Disable or delete the mod. If you only used the FOMOD zip, that's all you need.

**If you used `ck-install.ps1`:**

```powershell
.\tools\ck-uninstall.ps1 -Target "D:\MO2\mods\Dungeonform"
```

This removes only the files the install script recorded. It won't wipe your whole Data folder.

**CKPE:** Remove CKPE from your game folder separately if you don't want it anymore.

---

## Optional — Try the offline layout tool (no Skyrim needed)

Want to generate layout JSON on your PC without launching the game?

```powershell
git clone https://github.com/Syvit/Dungeonform.git
cd Dungeonform
python -m pip install -r requirements-dev.txt
pytest -q

$env:PYTHONPATH = "tools"
python -m dungeonform_gen `
  --request examples/requests/sample-dungeon-request.json `
  --pack examples/tiles `
  --out out/layout.json --pretty
```

More on that in [testing.md](testing.md) and [getting-started.md](getting-started.md).

---

## Something went wrong?

**Creation Kit crashes when you open generated cells**  
Install CKPE and launch through `ckpe_loader.exe`.

**MO2's CK can't see plugins**  
Set **Overwrite Steam AppID** to **1946180** on the CK executable.

**Steam error `V:0000065432`**  
Same AppID fix, or start CK from Steam.

**CK dies with `0x5041524M` or complains about long paths**  
Shorten your MO2 mod folder path. See the [CKPE FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended/wiki/CKPE-FAQ).

**No ESP or DLL after install**  
That's normal on scaffold builds for now. Use the offline generator on GitHub, or Mundusform from Nexus, until we finish GP-1.1.

**`ck-uninstall` won't run**  
The target folder needs `.dungeonform-install.json` from `ck-install.ps1`. FOMOD-only installs don't use that file — just remove the mod in your manager.

---

## Where to go next

- **Generate, bake, and polish in CK** → [creation-kit-integration.md](creation-kit-integration.md)
- **Publish a Nexus release** → [nexus-publishing.md](nexus-publishing.md)
- **Build Mundusform into this repo** → [getting-started.md](getting-started.md)
- **Run the test suite** → [testing.md](testing.md)
