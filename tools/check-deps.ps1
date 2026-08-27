<#
.SYNOPSIS
  Probe common Skyrim SE / Creation Kit / SSEEdit / Python paths. No downloads.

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
        [string]$Detail = ""
    )
    $mark = if ($Ok) { "OK     " } else { "MISSING" }
    if ($Detail) {
        Write-Host ("[{0}] {1} - {2}" -f $mark, $Name, $Detail)
    } else {
        Write-Host ("[{0}] {1}" -f $mark, $Name)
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
    # Skip roots on drives that are not mounted (avoids Join-Path noise).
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

if ($root) {
    Write-Status -Name "Skyrim SE" -Ok $true -Detail $root
} else {
    Write-Status -Name "Skyrim SE" -Ok $false -Detail "set DUNGEONFORM_SKYRIM_ROOT"
}

if ($root) {
    $ckPath = Join-Path $root "CreationKit.exe"
    $ckOk = Test-Path -LiteralPath $ckPath
    Write-Status -Name "Creation Kit" -Ok $ckOk -Detail $(if ($ckOk) { $ckPath } else { "install CK into game root" })
} else {
    Write-Status -Name "Creation Kit" -Ok $false -Detail "needs Skyrim root"
}

$dataEnv = $env:DUNGEONFORM_SKYRIM_DATA
if ($dataEnv) {
    Write-Status -Name "Data (env)" -Ok (Test-Path -LiteralPath $dataEnv) -Detail $dataEnv
} elseif ($root) {
    $data = Join-Path $root "Data"
    Write-Status -Name "Data" -Ok (Test-Path -LiteralPath $data) -Detail $data
} else {
    Write-Status -Name "Data" -Ok $false -Detail "set DUNGEONFORM_SKYRIM_DATA or Skyrim root"
}

$skseOk = $false
if ($root) {
    $skseOk = Test-Path -LiteralPath (Join-Path $root "skse64_loader.exe")
    Write-Status -Name "SKSE64 loader" -Ok $skseOk -Detail (Join-Path $root "skse64_loader.exe")
} else {
    Write-Status -Name "SKSE64 loader" -Ok $false
}

$ckpeOk = $false
if ($root) {
    $ckpeOk = (Test-Path -LiteralPath (Join-Path $root "ckpe_loader.exe")) -or
        (Test-Path -LiteralPath (Join-Path $root "CreationKitPlatformExtended.exe")) -or
        (Test-Path -LiteralPath (Join-Path $root "skyrim64_test.dll"))
}
Write-Status -Name "CKPE / CK Fixes (heuristic)" -Ok $ckpeOk -Detail "optional but strongly recommended"

$xedit = $env:DUNGEONFORM_SSEEDIT
if ($xedit) {
    Write-Status -Name "SSEEdit (env)" -Ok (Test-Path -LiteralPath $xedit) -Detail $xedit
} else {
    Write-Status -Name "SSEEdit (env)" -Ok $false -Detail "set DUNGEONFORM_SSEEDIT to SSEEdit.exe"
}

$py = Get-Command python -ErrorAction SilentlyContinue
if ($py) {
    Write-Status -Name "Python" -Ok $true -Detail $py.Source
} else {
    Write-Status -Name "Python" -Ok $false -Detail "install Python 3.10+"
}

Write-Host ""
Write-Host "See docs/dependencies/creation-kit-stack.md"
Write-Host "Install Data payload: tools/ck-install.ps1 -Target <Data-or-MO2-mod-folder>"
