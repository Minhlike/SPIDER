<#
.SYNOPSIS
Idempotent bootstrap and safe non-sensitive backup script for SPIDER OSINT Workstation.
Creates D:\SPIDER_LOCAL layout, isolated Desktop shortcut, regenerates catalog/bookmarks,
and backs up non-sensitive Workstation configs (never cookies, passwords, or sessions).
#>
param(
    [string]$LocalRoot = "D:\SPIDER_LOCAL",
    [switch]$SkipChromeSync
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$PythonExe = Join-Path $RepoRoot "runtime\venv\Scripts\python.exe"
$ChromeExe = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$HumanDir = Join-Path $LocalRoot "browser\human"
$AgentDir = Join-Path $LocalRoot "browser\agent"
$DashUrl = "file:///D:/PhanMem_Tools/SPIDER/workstation/dashboard/index.html"

# 1. Idempotent directory layout under D:\SPIDER_LOCAL
foreach ($sub in @("browser\human", "browser\agent", "cases", "evidence", "backups", "cache", "logs", "config")) {
    $p = Join-Path $LocalRoot $sub
    if (-not (Test-Path $p)) {
        New-Item -ItemType Directory -Force -Path $p | Out-Null
    }
}

# 2. Idempotent Desktop shortcut (places on active Shell Desktop and local Desktop fallback if distinct)
if (Test-Path $ChromeExe) {
    $desktopDirs = @([Environment]::GetFolderPath("Desktop"), (Join-Path $env:USERPROFILE "Desktop")) | Select-Object -Unique
    $wsh = New-Object -ComObject WScript.Shell
    foreach ($desktopDir in $desktopDirs) {
        if (-not (Test-Path $desktopDir)) { continue }
        $lnkPath = Join-Path $desktopDir "SPIDER OSINT Workstation.lnk"
        $sc = $wsh.CreateShortcut($lnkPath)
        $sc.TargetPath = $ChromeExe
        $sc.Arguments = "--user-data-dir=`"$HumanDir`" --no-first-run --no-default-browser-check `"$DashUrl`""
        $sc.WorkingDirectory = $LocalRoot
        $sc.Description = "SPIDER OSINT Workstation - Isolated Chrome Profile"
        $sc.IconLocation = "$ChromeExe,0"
        $sc.Save()
        Write-Output "Verified Desktop shortcut: $lnkPath"
    }
} else {
    Write-Warning "Chrome not found at $ChromeExe; skipped shortcut creation."
}

# 3. Rebuild registry assets (and sync Chrome bookmarks only if workstation Chrome is closed)
if (Test-Path $PythonExe) {
    $runningHuman = Get-CimInstance Win32_Process -Filter "Name='chrome.exe'" -ErrorAction SilentlyContinue |
        Where-Object { $_.CommandLine -like "*$HumanDir*" }
    Push-Location $RepoRoot
    try {
        if ($SkipChromeSync -or $runningHuman) {
            if ($runningHuman) {
                Write-Warning "Workstation Chrome is running; rebuilding repo assets without touching live Bookmarks."
            }
            & $PythonExe "workstation\scripts\build_registry_assets.py"
        } else {
            & $PythonExe "workstation\scripts\build_registry_assets.py" "--sync-chrome-bookmarks" "--chrome-bookmarks-path" (Join-Path $HumanDir "Default\Bookmarks")
        }
        if ($LASTEXITCODE -ne 0) { throw "build_registry_assets.py failed" }
    } finally {
        Pop-Location
    }
}

# 4. Safe non-sensitive backup (NO cookies, NO passwords, NO session files)
$stamp = Get-Date -Format "yyyyMMdd"
$backupDir = Join-Path $LocalRoot "backups\workstation_$stamp"
New-Item -ItemType Directory -Force -Path $backupDir | Out-Null

$safeItems = @(
    "config\tool_registry.json",
    "config\tool_registry.schema.json",
    "config\workstation_policy.yaml",
    "workstation\bookmarks\spider_osint_bookmarks.html",
    "workstation\config\extensions_manifest.json",
    "workstation\config\saved_tab_groups.json",
    "workstation\config\software_roadmap.json",
    "workstation\config\mcp_servers.sample.json",
    "workstation\config\agent_browser_profile.json"
)
foreach ($rel in $safeItems) {
    $src = Join-Path $RepoRoot $rel
    if (Test-Path $src) {
        $dst = Join-Path $backupDir (Split-Path $rel -Leaf)
        Copy-Item -Path $src -Destination $dst -Force
    }
}
$dashDst = Join-Path $backupDir "dashboard"
Copy-Item -Path (Join-Path $RepoRoot "workstation\dashboard") -Destination $dashDst -Recurse -Force
Write-Output "Safe non-sensitive backup saved to: $backupDir"
