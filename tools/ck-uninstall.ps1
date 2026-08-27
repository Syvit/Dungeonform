<#
.SYNOPSIS
  Remove files previously installed by ck-install.ps1 (stamp-based; never wipes whole Data).

.PARAMETER Target
  Data root that contains .dungeonform-install.json

.PARAMETER DryRun
  Print deletions without removing.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Target,

    [switch]$DryRun,

    [string]$StampFile = ".dungeonform-install.json"
)

$ErrorActionPreference = "Stop"

if (-not [System.IO.Path]::IsPathRooted($Target)) {
    $Target = Join-Path (Get-Location) $Target
}
if (-not (Test-Path -LiteralPath $Target)) {
    throw "Target not found: $Target"
}
$Target = (Resolve-Path -LiteralPath $Target).Path
$stampPath = Join-Path $Target $StampFile
if (-not (Test-Path -LiteralPath $stampPath)) {
    throw "Install stamp not found: $stampPath (nothing to uninstall)"
}

$stamp = Get-Content -Raw -Path $stampPath | ConvertFrom-Json
$removed = 0
foreach ($rel in $stamp.files) {
    $path = Join-Path $Target $rel
    if (Test-Path -LiteralPath $path) {
        if ($DryRun) {
            Write-Host "[dry-run] remove $rel"
        } else {
            Remove-Item -LiteralPath $path -Force
            Write-Host "removed: $rel"
        }
        $removed++
    } else {
        Write-Host "already gone: $rel"
    }
}

if ($DryRun) {
    Write-Host "[dry-run] would remove stamp: $StampFile"
} else {
    Remove-Item -LiteralPath $stampPath -Force
    Write-Host "stamp removed: $StampFile"
}

Write-Host "done. removedEntries=$removed"
