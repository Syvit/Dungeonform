<#
.SYNOPSIS
  Probe Skyrim SE / Creation Kit / CKPE / SSEEdit / Python paths. No downloads.

.PARAMETER SkyrimRoot
  Override game root (else DUNGEONFORM_SKYRIM_ROOT or common Steam paths).
#>
[CmdletBinding()]
param(
    [string]$SkyrimRoot = $env:DUNGEONFORM_SKYRIM_ROOT
)

function Write-Status {
    param(
        [string]$Name,
        [bool]$Ok,
        [string]$Detail = "",
        [ValidateSet("required", "recommended", "info")]
        [string]$Tier = "info"
    )
    $mark = if ($Ok) { "OK     " } else { "MISSING" }
    $prefix = switch ($Tier) {
        "required" { "REQ" }
        "recommended" { "REC" }
        default { "   " }
    }
    if ($Detail) {
        Write-Host ("[{0}][{1}] {2} - {3}" -f $mark, $prefix, $Name, $Detail)
    } else {
        Write-Host ("[{0}][{1}] {2}" -f $mark, $prefix, $Name)
    }
}

$candidates = @()
if ($SkyrimRoot) { $candidates += $SkyrimRoot }
$candidates += @(
    "C:\Program Files (x86)\Steam\steamapps\common\Skyrim Special Edition",
    "C:\Program Files\Steam\steamapps\common\Skyrim Special Edition",
    "D:\SteamLibrary\steamapps\common\Skyrim Special Edition",
    "E:\SteamLibrary\steamapps\common\Skyrim Special Edition"
)

$root = $null
foreach ($c in $candidates) {
    if (-not $c) { continue }
    if ($c -match '^[A-Za-z]:') {
        $drive = $c.Substring(0, 2)
        if (-not (Test-Path -LiteralPath $drive)) { continue }
    }
    $exe = Join-Path $c "SkyrimSE.exe"
    if (Test-Path -LiteralPath $exe) {
        $root = $c
        break
    }
}

Write-Host "Dungeonform dependency check"
Write-Host "============================"
Write-Host "REQ = required toolbench/runtime   REC = recommended"
Write-Host ""

if ($root) {
    Write-Status -Name "Skyrim SE" -Ok $true -Detail $root -Tier required
} else {
    Write-Status -Name "Skyrim SE" -Ok $false -Detail "set DUNGEONFORM_SKYRIM_ROOT" -Tier required
}

if ($root) {
    $ckPath = Join-Path $root "CreationKit.exe"
    $ckOk = Test-Path -LiteralPath $ckPath
    Write-Status -Name "Creation Kit" -Ok $ckOk -Detail $(if ($ckOk) { $ckPath } else { "Steam AppID 1946180" }) -Tier required
} else {
    Write-Status -Name "Creation Kit" -Ok $false -Detail "needs Skyrim root" -Tier required
}

# CKPE is a HARD toolbench dependency (Nexus 71371).
$ckpeLoader = $env:DUNGEONFORM_CKPE_LOADER
$ckpeOk = $false
$ckpeDetail = "install Nexus 71371 next to CreationKit.exe; launch ckpe_loader.exe"
if ($ckpeLoader -and (Test-Path -LiteralPath $ckpeLoader)) {
    $ckpeOk = $true
    $ckpeDetail = $ckpeLoader
} elseif ($root) {
    $candidatesCkpe = @(
        (Join-Path $root "ckpe_loader.exe"),
        (Join-Path $root "CreationKitPlatformExtended.exe")
    )
    foreach ($p in $candidatesCkpe) {
        if (Test-Path -LiteralPath $p) {
            $ckpeOk = $true
            $ckpeDetail = $p
            break
        }
    }
    if (-not $ckpeOk) {
        # Legacy SSE CK Fixes DLL — not sufficient, but note presence
        $legacy = Join-Path $root "skyrim64_test.dll"
        if (Test-Path -LiteralPath $legacy) {
            $ckpeDetail = "found legacy SSE CK Fixes (skyrim64_test.dll) - upgrade to CKPE 71371"
        }
    }
}
Write-Status -Name "CKPE (Nexus 71371)" -Ok $ckpeOk -Detail $ckpeDetail -Tier required

$dataEnv = $env:DUNGEONFORM_SKYRIM_DATA
if ($dataEnv) {
    Write-Status -Name "Data (env)" -Ok (Test-Path -LiteralPath $dataEnv) -Detail $dataEnv -Tier required
} elseif ($root) {
    $data = Join-Path $root "Data"
    Write-Status -Name "Data" -Ok (Test-Path -LiteralPath $data) -Detail $data -Tier required
} else {
    Write-Status -Name "Data" -Ok $false -Detail "set DUNGEONFORM_SKYRIM_DATA or Skyrim root" -Tier required
}

$skseOk = $false
if ($root) {
    $skseOk = Test-Path -LiteralPath (Join-Path $root "skse64_loader.exe")
    Write-Status -Name "SKSE64 loader" -Ok $skseOk -Detail (Join-Path $root "skse64_loader.exe") -Tier recommended
} else {
    Write-Status -Name "SKSE64 loader" -Ok $false -Tier recommended
}

$addrOk = $false
if ($root) {
    $addrOk = (Test-Path -LiteralPath (Join-Path $root "Data\SKSE\Plugins\version-*.bin")) -or
        (Test-Path -LiteralPath (Join-Path $root "Data\SKSE\Plugins\versionlib-*.bin")) -or
        (@(Get-ChildItem -ErrorAction SilentlyContinue -Path (Join-Path $root "Data\SKSE\Plugins") -Filter "version*.bin").Count -gt 0)
}
Write-Status -Name "Address Library (heuristic)" -Ok $addrOk -Detail "Data/SKSE/Plugins/version*.bin" -Tier recommended

$xedit = $env:DUNGEONFORM_SSEEDIT
if ($xedit) {
    Write-Status -Name "SSEEdit (env)" -Ok (Test-Path -LiteralPath $xedit) -Detail $xedit -Tier required
} else {
    Write-Status -Name "SSEEdit (env)" -Ok $false -Detail "set DUNGEONFORM_SSEEDIT to SSEEdit.exe" -Tier required
}

$py = Get-Command python -ErrorAction SilentlyContinue
if ($py) {
    Write-Status -Name "Python" -Ok $true -Detail $py.Source -Tier required
} else {
    Write-Status -Name "Python" -Ok $false -Detail "install Python 3.10+" -Tier required
}

Write-Host ""
Write-Host "CKPE is required for Creation Kit sessions (navmesh polish after bake)."
Write-Host "MO2: set Overwrite Steam AppID 1946180 for CK / ckpe_loader."
Write-Host "See docs/dependencies/creation-kit-stack.md and companion-tools.md"
Write-Host 'Data payload: tools/ck-install.ps1 -Target <Data-or-MO2-mod-folder>'
