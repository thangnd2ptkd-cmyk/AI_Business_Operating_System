<#
Setup_dev_env.ps1 — Phase 0: dung moi truong dev cho MAY_CHU (backend FastAPI)

Idempotent: chay lai nhieu lan khong loi neu da cai roi.
Lam gi:
  1. Kiem tra / cai Python 3.12 qua winget
  2. Kiem tra / cai PostgreSQL 17 qua winget (silent, superuser postgres/postgres cho moi truong dev local)
  3. Tao database + user rieng cho project (khong dung superuser cho app)
  4. Tao virtualenv trong MAY_CHU/.venv, cai requirements.txt
  5. Copy .env.example -> .env neu chua co
  6. Chay `alembic upgrade head` de ap DDL len Postgres trong (bang chung Phase 0 chay duoc)
  7. Khoi dong nhanh app, goi GET /health, in ket qua

Chi danh cho moi truong dev local. KHONG dung script nay cho production.
#>

param(
    [string]$DbName = "project_audit_dev",
    [string]$DbUser = "project_audit_app",
    [string]$DbPassword = "project_audit_app_dev_pw",
    [string]$PgSuperPassword = "postgres_dev_pw",
    [int]$PgPort = 5432
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot   # MAY_CHU/
Set-Location $root

function Refresh-Path {
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" +
                [System.Environment]::GetEnvironmentVariable("Path","User")
}

Write-Host "== Buoc 1/7: Python ==" -ForegroundColor Cyan
Refresh-Path
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    winget install --id Python.Python.3.12 --source winget --silent `
        --accept-package-agreements --accept-source-agreements
    Refresh-Path
}
python --version

Write-Host "== Buoc 2/7: PostgreSQL ==" -ForegroundColor Cyan
# Dung ban 18 — ban 17 tren winget dang bi EnterpriseDB tra 403 Forbidden khi tai (da kiem tra rieng).
$pgInstalled = winget list --id PostgreSQL.PostgreSQL.18 --source winget 2>$null | Select-String "PostgreSQL"
if (-not $pgInstalled) {
    winget install --id PostgreSQL.PostgreSQL.18 --source winget --silent `
        --accept-package-agreements --accept-source-agreements `
        --override "--mode unattended --unattendedmodeui minimal --superpassword $PgSuperPassword --servicename postgresql-x64-18 --serverport $PgPort --enable_acledit 1"
}

$pgBin = Get-ChildItem "C:\Program Files\PostgreSQL" -Directory -ErrorAction SilentlyContinue |
         Sort-Object Name -Descending | Select-Object -First 1 |
         ForEach-Object { Join-Path $_.FullName "bin" }
if (-not $pgBin -or -not (Test-Path $pgBin)) {
    throw "Khong tim thay thu muc cai PostgreSQL. Kiem tra lai winget install ben tren."
}
$env:PGPASSWORD = $PgSuperPassword
$psql = Join-Path $pgBin "psql.exe"

Write-Host "== Buoc 3/7: Tao database + user cho app ==" -ForegroundColor Cyan
$roleExists = & $psql -h localhost -p $PgPort -U postgres -tAc "SELECT 1 FROM pg_roles WHERE rolname='$DbUser'"
if ($roleExists -ne "1") {
    & $psql -h localhost -p $PgPort -U postgres -c "CREATE ROLE $DbUser LOGIN PASSWORD '$DbPassword';"
}
$dbExists = & $psql -h localhost -p $PgPort -U postgres -tAc "SELECT 1 FROM pg_database WHERE datname='$DbName'"
if ($dbExists -ne "1") {
    & $psql -h localhost -p $PgPort -U postgres -c "CREATE DATABASE $DbName OWNER $DbUser;"
}
& $psql -h localhost -p $PgPort -U postgres -d $DbName -c "CREATE EXTENSION IF NOT EXISTS pgcrypto;"
Remove-Item Env:\PGPASSWORD

Write-Host "== Buoc 4/7: virtualenv + requirements ==" -ForegroundColor Cyan
if (-not (Test-Path "$root\.venv")) {
    python -m venv "$root\.venv"
}
$venvPy = "$root\.venv\Scripts\python.exe"
& $venvPy -m pip install --upgrade pip | Out-Null
& $venvPy -m pip install -r "$root\requirements.txt"

Write-Host "== Buoc 5/7: file .env ==" -ForegroundColor Cyan
if (-not (Test-Path "$root\.env")) {
    $envContent = Get-Content "$root\.env.example" -Raw
    $envContent = $envContent -replace "DB_USER_PLACEHOLDER", $DbUser
    $envContent = $envContent -replace "DB_PASSWORD_PLACEHOLDER", $DbPassword
    $envContent = $envContent -replace "DB_NAME_PLACEHOLDER", $DbName
    $envContent = $envContent -replace "DB_PORT_PLACEHOLDER", "$PgPort"
    Set-Content -Path "$root\.env" -Value $envContent -NoNewline
}

Write-Host "== Buoc 6/7: alembic upgrade head ==" -ForegroundColor Cyan
Push-Location $root
& "$root\.venv\Scripts\alembic.exe" upgrade head
Pop-Location

Write-Host "== Buoc 7/7: kiem tra app khoi dong (GET /health) ==" -ForegroundColor Cyan
$proc = Start-Process -FilePath "$root\.venv\Scripts\uvicorn.exe" `
    -ArgumentList "app.main:app --host 127.0.0.1 --port 8010" `
    -WorkingDirectory $root -PassThru -WindowStyle Hidden
Start-Sleep -Seconds 3
try {
    $resp = Invoke-RestMethod -Uri "http://127.0.0.1:8010/health" -Method Get -TimeoutSec 5
    Write-Host "GET /health ->" ($resp | ConvertTo-Json -Compress) -ForegroundColor Green
} finally {
    Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
}

Write-Host "`nHoan tat Phase 0 setup." -ForegroundColor Green
