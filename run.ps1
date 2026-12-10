$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

Write-Host "========================================"
Write-Host " Smart HRM Automation Dashboard"
Write-Host "========================================"

# Step 1: Check virtual environment

$Python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {

    Write-Host "Virtual environment not found." -ForegroundColor Red

    Write-Host "Please run setup.ps1 first."

    exit 1
}

Write-Host "[1/4] Virtual environment verified."

# Step 2: Verify dependencies

Write-Host "[2/4] Checking dependencies..."

& $Python -m pip check

if ($LASTEXITCODE -ne 0) {

    throw "Dependency verification failed. Run setup.ps1."
}

# Step 3: Check ChromeDriver

Write-Host "[3/4] Checking ChromeDriver..."

$DriverPath = Join-Path $PSScriptRoot "drivers\chromedriver.exe"

if ($env:SE_CHROMEDRIVER) {

    if (-not (Test-Path $env:SE_CHROMEDRIVER)) {
        throw "Configured ChromeDriver path does not exist."
    }

    Write-Host "Configured ChromeDriver available."

} elseif (Test-Path $DriverPath) {

    Write-Host "Local ChromeDriver available."

} else {

    Write-Host "Automatic Selenium Manager will be used."

    Write-Host "For manual driver setup:"
    Write-Host ".\setup.ps1 -DownloadChromeDriver"
}

# Step 4: Start FastAPI server

Write-Host "[4/4] Starting FastAPI server..."

Write-Host ""
Write-Host "Dashboard: http://127.0.0.1:8000"
Write-Host "Swagger:   http://127.0.0.1:8000/docs"
Write-Host ""
Write-Host "Press Ctrl+C to stop the server."
Write-Host ""

& $Python -m uvicorn app.main:app `
    --host 127.0.0.1 `
    --port 8000 `
    --reload

if ($LASTEXITCODE -ne 0) {
    throw "FastAPI server exited with an error."
}