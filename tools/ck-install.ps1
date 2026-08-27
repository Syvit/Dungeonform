<#
.SYNOPSIS
  Install Dungeonform packaging/ck-data into Skyrim Data or an MO2 mod folder.

.PARAMETER Target
  Destination Data root (folder that will contain .esp / Dungeonform / Mundusform / ...).

.PARAMETER DryRun
  Print actions without copying.

.PARAMETER Manifest
  Path to packaging/manifest.json.

.PARAMETER SourceRoot
  Path to packaging/ck-data.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Target,

    [switch]$DryRun,

    [string]$Manifest = "",

    [string]$SourceRoot = ""
)

$ErrorActionPreference = "Stop"
$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
if (-not $Manifest) {
    $Manifest = Join-Path $repoRoot "packaging\manifest.json"
}
if (-not $SourceRoot) {
    $SourceRoot = Join-Path $repoRoot "packaging\ck-data"
}

$Manifest = (Resolve-Path $Manifest).Path
$SourceRoot = (Resolve-Path $SourceRoot).Path
$man = Get-Content -Raw -Path $Manifest | ConvertFrom-Json

if (-not [System.IO.Path]::IsPathRooted($Target)) {
    $Target = Join-Path (Get-Location) $Target
}
if (-not (Test-Path -LiteralPath $Target)) {
    if ($DryRun) {
        Write-Host "[dry-run] would create target: $Target"
    } else {
        New-Item -ItemType Directory -Path $Target -Force | Out-Null
    }
}
if (Test-Path -LiteralPath $Target) {
    $Target = (Resolve-Path -LiteralPath $Target).Path
}

$installed = @()
$skipped = @()

foreach ($entry in $man.entries) {
    $src = Join-Path $SourceRoot $entry.source
    $dest = Join-Path $Target $entry.dest
    $required = [bool]$entry.required

    if (-not (Test-Path -LiteralPath $src)) {
        if ($required) {
            throw "Required source missing: $($entry.source) ($src)"
        }
        Write-Host "skip (missing optional): $($entry.id) -> $($entry.dest)"
        $skipped += $entry.id
        continue
    }

    $destDir = Split-Path -Parent $dest
    if ($DryRun) {
        Write-Host "[dry-run] copy $($entry.source) -> $($entry.dest)"
    } else {
        if (-not (Test-Path -LiteralPath $destDir)) {
            New-Item -ItemType Directory -Path $destDir -Force | Out-Null
        }
        Copy-Item -LiteralPath $src -Destination $dest -Force
        Write-Host "installed: $($entry.dest)"
    }
    $installed += [pscustomobject]@{ id = $entry.id; dest = $entry.dest }
}

$stampName = $man.stampFile
if (-not $stampName) { $stampName = ".dungeonform-install.json" }
$stampPath = Join-Path $Target $stampName
$stamp = [ordered]@{
    name      = $man.name
    version   = $man.version
    installed = (Get-Date -Format o)
    files     = @($installed | ForEach-Object { $_.dest })
    skipped   = @($skipped)
    manifest  = $Manifest
}

if ($DryRun) {
    Write-Host "[dry-run] would write stamp: $stampPath"
    Write-Host "[dry-run] files: $($stamp.files -join ', ')"
} else {
    ($stamp | ConvertTo-Json -Depth 6) | Set-Content -Path $stampPath -Encoding UTF8
    Write-Host "stamp written: $stampPath"
}

Write-Host "done. installed=$($installed.Count) skippedOptional=$($skipped.Count)"
