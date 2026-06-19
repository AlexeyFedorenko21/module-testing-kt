# ============================================================================
#  run.ps1 - brings up OpenCart in Docker and runs the Selenium autotests.
#  Run AFTER installing Docker Desktop (see README / instructions).
#  Usage:  right click the file -> "Run with PowerShell"
#          or in a terminal:  .\run.ps1
# ============================================================================

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "==> 1/5  Checking Docker..." -ForegroundColor Cyan
docker --version
docker compose version

Write-Host "`n==> 2/5  Starting containers (OpenCart + MariaDB + phpMyAdmin)..." -ForegroundColor Cyan
# Explicit project name: the folder name is non-ASCII, so Compose cannot derive one.
docker compose -p opencart up -d
docker compose -p opencart ps

Write-Host "`n==> 3/5  Waiting for the shop at http://localhost:8080 (up to 3 min)..." -ForegroundColor Cyan
$ok = $false
for ($i = 1; $i -le 36; $i++) {
    try {
        $r = Invoke-WebRequest -Uri "http://localhost:8080" -UseBasicParsing -TimeoutSec 5
        if ($r.StatusCode -eq 200) { $ok = $true; break }
    } catch { }
    Start-Sleep -Seconds 5
    Write-Host ("   ...still waiting ({0} sec)" -f ($i * 5))
}
if ($ok) {
    Write-Host "   Shop is up!" -ForegroundColor Green
} else {
    Write-Host "   Shop did not respond yet - open http://localhost:8080 manually to check." -ForegroundColor Yellow
}

Write-Host "`n==> 4/5  Preparing Python venv and dependencies..." -ForegroundColor Cyan
if (-not (Test-Path ".venv")) { py -m venv .venv }
.\.venv\Scripts\python.exe -m pip install -q --upgrade pip
.\.venv\Scripts\python.exe -m pip install -q -r requirements.txt

Write-Host "`n==> 5/5  Running autotests (pytest)..." -ForegroundColor Cyan
.\.venv\Scripts\python.exe -m pytest -v --html=report.html --self-contained-html

Write-Host "`nDone. HTML report: report.html (open it in a browser)." -ForegroundColor Green
Write-Host "Stop the site later with:  docker compose -p opencart down" -ForegroundColor DarkGray
