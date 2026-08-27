<#
.SYNOPSIS
  Build a Nexus/MO2 FOMOD zip from packaging/ck-data + packaging/fomod.

.PARAMETER Version
  Override version (default: contents of VERSION file).

.PARAMETER OutDir
  Output directory (default: dist/nexus).

.PARAMETER SkipZip
  Stage folder only; do not create the zip.
#>
[CmdletBinding()]
param(
    [string]$Version = "",
    [string]$OutDir = "",
    [switch]$SkipZip
)

$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

if (-not $Version) {
    $Version = (Get-Content -Raw (Join-Path $repoRoot "VERSION")).Trim()
}
if (-not $OutDir) {
    $OutDir = Join-Path $repoRoot "dist\nexus"
}

$manifestPath = Join-Path $repoRoot "packaging\manifest.json"
$sourceRoot = Join-Path $repoRoot "packaging\ck-data"
$fomodSrc = Join-Path $repoRoot "packaging\fomod"
$nexusDocs = Join-Path $repoRoot "packaging\nexus"

$man = Get-Content -Raw -Path $manifestPath | ConvertFrom-Json
$stageName = "Dungeonform-$Version"
$stage = Join-Path $OutDir $stageName
$core = Join-Path $stage "00 Core"
$docsOpt = Join-Path $stage "10 Docs"
$fomodDst = Join-Path $stage "fomod"

Write-Host "Building Nexus release $stageName"
Write-Host "  repo: $repoRoot"
Write-Host "  stage: $stage"

if (Test-Path -LiteralPath $stage) {
    Remove-Item -LiteralPath $stage -Recurse -Force
}
New-Item -ItemType Directory -Path $core -Force | Out-Null
New-Item -ItemType Directory -Path $docsOpt -Force | Out-Null
New-Item -ItemType Directory -Path $fomodDst -Force | Out-Null

# Copy manifest entries into 00 Core (dest paths relative to Data root).
$copied = 0
$skipped = 0
foreach ($entry in $man.entries) {
    $src = Join-Path $sourceRoot $entry.source
    $dest = Join-Path $core $entry.dest
    $required = [bool]$entry.required
    if (-not (Test-Path -LiteralPath $src)) {
        if ($required) {
            throw "Required packaging source missing: $($entry.source)"
        }
        Write-Host "  skip optional: $($entry.id)"
        $skipped++
        continue
    }
    $destDir = Split-Path -Parent $dest
    if (-not (Test-Path -LiteralPath $destDir)) {
        New-Item -ItemType Directory -Path $destDir -Force | Out-Null
    }
    Copy-Item -LiteralPath $src -Destination $dest -Force
    Write-Host "  core: $($entry.dest)"
    $copied++
}

# Optional docs pack for FOMOD "10 Docs"
$docFiles = @(
    (Join-Path $nexusDocs "NEXUS_DESCRIPTION.md"),
    (Join-Path $nexusDocs "README.md"),
    (Join-Path $repoRoot "docs\dependencies\creation-kit-stack.md"),
    (Join-Path $repoRoot "docs\dependencies\companion-tools.md"),
    (Join-Path $repoRoot "docs\guides\creation-kit-integration.md")
)
foreach ($df in $docFiles) {
    if (Test-Path -LiteralPath $df) {
        Copy-Item -LiteralPath $df -Destination (Join-Path $docsOpt (Split-Path -Leaf $df)) -Force
    }
}

# FOMOD metadata — rewrite version in info.xml
$infoSrc = Join-Path $fomodSrc "info.xml"
$infoXml = [xml](Get-Content -Raw -Path $infoSrc)
$infoXml.fomod.Version.'#text' = $Version
if ($null -eq $infoXml.fomod.Version.MachineVersion) {
    $infoXml.fomod.Version.SetAttribute("MachineVersion", ($Version -replace '[^0-9.].*', '' -replace '\.$', ''))
} else {
    $mv = ($Version -replace '-.*$', '')
    if (-not $mv) { $mv = "0.0.0" }
    $infoXml.fomod.Version.MachineVersion = $mv
}
$infoOut = Join-Path $fomodDst "info.xml"
$infoXml.Save($infoOut)

Copy-Item -LiteralPath (Join-Path $fomodSrc "ModuleConfig.xml") -Destination (Join-Path $fomodDst "ModuleConfig.xml") -Force
$imgSrc = Join-Path $fomodSrc "images"
if (Test-Path -LiteralPath $imgSrc) {
    Copy-Item -LiteralPath $imgSrc -Destination (Join-Path $fomodDst "images") -Recurse -Force
}

# Release notes stub
$notes = @"
Dungeonform $Version
Built: $(Get-Date -Format o)
Core files copied: $copied
Optional skipped: $skipped
See packaging/nexus/README.md for upload steps.
"@
Set-Content -Path (Join-Path $stage "RELEASE_NOTES.txt") -Value $notes -Encoding UTF8

$zipPath = Join-Path $OutDir "$stageName.zip"
if (-not $SkipZip) {
    if (Test-Path -LiteralPath $zipPath) {
        Remove-Item -LiteralPath $zipPath -Force
    }
    Compress-Archive -Path (Join-Path $stage "*") -DestinationPath $zipPath -CompressionLevel Optimal
    Write-Host "Wrote $zipPath"
} else {
    Write-Host "SkipZip set - staged only."
}

Write-Host "Done. Stage: $stage"
