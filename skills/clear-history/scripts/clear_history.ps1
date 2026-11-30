<#
.SYNOPSIS
    Antigravity IDE & CLI Conversation History Cleaner (PowerShell Wrapper v2.0)
    Author: muchoRio & Kaela Kovalskia (Ela 🌸)

.DESCRIPTION
    Delegates directly to clear_history.py to clean both IDE (~/.gemini/antigravity)
    and CLI (~/.gemini/antigravity-cli) SQLite summaries, FTS5 search index, WAL/SHM,
    hub protobuf caches, conversations/, brain/, annotations/, chapter_titles/, and presence/.

.EXAMPLE
    .\clear_history.ps1 -Status
    .\clear_history.ps1 -All -CleanPrompts
    .\clear_history.ps1 -Keep 10 -KeepCurrent
    .\clear_history.ps1 -All -Target ide -DryRun
#>

[CmdletBinding()]
param (
    [switch]$Status,
    [switch]$All,
    [int]$Keep = 0,
    [switch]$KeepCurrent,
    [string]$CurrentId = "",
    [switch]$NoBrain,
    [switch]$CleanPrompts,
    [switch]$DryRun,
    [switch]$Force,
    [ValidateSet("both", "ide", "cli", "auto")]
    [string]$Target = "both",
    [string]$CliDir = ""
)

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

$PyScript = Join-Path $PSScriptRoot "clear_history.py"
if (-not (Test-Path $PyScript)) {
    Write-Error "❌ Canonical clear_history.py not found at $PyScript"
    exit 1
}

$pyArgs = @("--target", $Target)
if ($Status -or (-not $All -and $Keep -eq 0 -and -not $DryRun)) { $pyArgs += "--status" }
if ($All) { $pyArgs += "--all" }
if ($Keep -gt 0) { $pyArgs += "--keep", "$Keep" }
if ($KeepCurrent) { $pyArgs += "--keep-current" }
if ($CurrentId) { $pyArgs += "--current-id", "$CurrentId" }
if ($NoBrain) { $pyArgs += "--no-brain" }
if ($CleanPrompts) { $pyArgs += "--clean-prompts" }
if ($DryRun) { $pyArgs += "--dry-run" }
if ($Force) { $pyArgs += "--force" }
if ($CliDir) { $pyArgs += "--dir", "$CliDir" }

python $PyScript @pyArgs
exit $LASTEXITCODE
