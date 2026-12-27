<#
.SYNOPSIS
  AgentSkills one-line installer for Windows PowerShell.
.EXAMPLE
  .\scripts\install.ps1 -List
  .\scripts\install.ps1 -Category manuscript
  .\scripts\install.ps1 -Skills blind-check,table-forge -Agent claude
#>
param(
    [switch]$List,
    [switch]$All,
    [string[]]$Category = @(),
    [string[]]$Skills = @(),
    [ValidateSet("codex", "claude", "claude-project")]
    [string]$Agent = "codex",
    [string]$Target = "",
    [string]$LocalRoot = "",
    [switch]$Force,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $py) {
    Write-Error "Python 3.9+ is required in PATH."
    exit 2
}

$pyArgs = @()
if ($List) { $pyArgs += "--list" }
if ($All) { $pyArgs += "--all" }
foreach ($c in $Category) {
    if ($c) { $pyArgs += @("--category", $c) }
}
$pyArgs += @("--agent", $Agent)
if ($Target) { $pyArgs += @("--target", $Target) }
if ($LocalRoot) { $pyArgs += @("--local-root", $LocalRoot) }
if ($Force) { $pyArgs += "--force" }
if ($DryRun) { $pyArgs += "--dry-run" }
foreach ($s in $Skills) {
    if ($s) { $pyArgs += $s }
}

$scriptDir = if ($PSScriptRoot) { $PSScriptRoot } else { "" }
$localPy = if ($scriptDir) { Join-Path $scriptDir "install.py" } else { "" }
$localCat = if ($scriptDir) { Join-Path (Split-Path $scriptDir -Parent) "catalog.json" } else { "" }

if ($localPy -and (Test-Path $localPy) -and (Test-Path $localCat)) {
    & $py.Source $localPy @pyArgs
    exit $LASTEXITCODE
}

$tmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("agentskills-hub-" + [System.Guid]::NewGuid().ToString("N"))
try {
    git clone --depth 1 --quiet https://github.com/liujunnbb-star/AgentSkills.git $tmpDir
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    & $py.Source (Join-Path $tmpDir "scripts\install.py") @pyArgs
    exit $LASTEXITCODE
} finally {
    if (Test-Path $tmpDir) { Remove-Item -Recurse -Force $tmpDir -ErrorAction SilentlyContinue }
}
