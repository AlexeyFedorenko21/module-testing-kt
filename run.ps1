# ============================================================================
#  run.ps1 — поднимает сайт OpenCart в Docker и прогоняет автотесты.
#  Запускать ПОСЛЕ установки Docker Desktop (см. README / инструкцию).
#  Использование:  правый клик по файлу → "Run with PowerShell"
#                  или в терминале:  .\run.ps1
# ============================================================================

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "==> 1/5  Проверяю Docker..." -ForegroundColor Cyan
docker --version
docker compose version

Write-Host "`n==> 2/5  Поднимаю контейнеры (OpenCart + MariaDB + phpMyAdmin)..." -ForegroundColor Cyan
docker compose up -d
docker ps

Write-Host "`n==> 3/5  Жду, пока магазин ответит на http://localhost:8080 (до 3 минут)..." -ForegroundColor Cyan
$ok = $false
for ($i = 1; $i -le 36; $i++) {
    try {
        $r = Invoke-WebRequest -Uri "http://localhost:8080" -UseBasicParsing -TimeoutSec 5
        if ($r.StatusCode -eq 200) { $ok = $true; break }
    } catch { }
    Start-Sleep -Seconds 5
    Write-Host "   ...ещё жду ($($i*5) сек)"
}
if ($ok) { Write-Host "   Магазин доступен!" -ForegroundColor Green }
else { Write-Host "   Сайт пока не ответил — проверьте http://localhost:8080 вручную." -ForegroundColor Yellow }

Write-Host "`n==> 4/5  Готовлю Python-окружение и зависимости..." -ForegroundColor Cyan
if (-not (Test-Path ".venv")) { py -m venv .venv }
.\.venv\Scripts\python.exe -m pip install -q --upgrade pip
.\.venv\Scripts\python.exe -m pip install -q -r requirements.txt

Write-Host "`n==> 5/5  Запускаю автотесты (pytest)..." -ForegroundColor Cyan
.\.venv\Scripts\python.exe -m pytest -v --html=report.html --self-contained-html

Write-Host "`nГотово. HTML-отчёт: report.html (откройте в браузере)." -ForegroundColor Green
Write-Host "Остановить сайт потом:  docker compose down" -ForegroundColor DarkGray
