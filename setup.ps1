param(
    [switch]$DownloadChromeDriver
)

$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

Write-Host "========================================"
Write-Host " Smart HRM Automation Dashboard Setup"
Write-Host "========================================"

# Step 1: Check Python

Write-Host "`n[1/7] Checking Python..."

$BasePython = $null

foreach ($Candidate in @("python", "py")) {

    if (-not (Get-Command $Candidate -ErrorAction SilentlyContinue)) {
        continue
    }

    try {

        $DetectedPython = & $Candidate -c "import sys; print(sys.executable)" 2>$null

        if ($LASTEXITCODE -eq 0 -and $DetectedPython) {

            $DetectedPython = (
                $DetectedPython | Select-Object -Last 1
            ).Trim()

            if (Test-Path -LiteralPath $DetectedPython -PathType Leaf) {

                $BasePython = $DetectedPython

                Write-Host "Python detected using: $Candidate"

                break
            }
        }

    } catch {

        continue
    }
}

if (-not $BasePython) {

    throw "Python was not found. Install Python from https://www.python.org/downloads/ and ensure python or py is available."
}

Write-Host "Python executable: $BasePython"

& $BasePython --version

if ($LASTEXITCODE -ne 0) {
    throw "Python execution failed."
}

# Step 2: Create virtual environment

Write-Host "`n[2/7] Checking virtual environment..."

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {

    & $BasePython -m venv .venv

    if ($LASTEXITCODE -ne 0) {
        throw "Virtual environment creation failed."
    }

    Write-Host "Virtual environment created."

} else {

    Write-Host "Virtual environment already exists."
}

$Python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

# Step 3: Install dependencies

Write-Host "`n[3/7] Installing dependencies..."

& $Python -m pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    throw "Dependency installation failed."
}

# Step 4: Verify dependencies

Write-Host "`n[4/7] Verifying dependencies..."

& $Python -m pip check

if ($LASTEXITCODE -ne 0) {
    throw "Dependency verification failed."
}

# Step 5: Create required folders

Write-Host "`n[5/7] Creating required folders..."

New-Item -ItemType Directory -Force `
    -Path drivers, logs, output, screenshots |
    Out-Null

# Step 6: Configure ChromeDriver

Write-Host "`n[6/7] Checking ChromeDriver..."

$DriverPath = Join-Path $PSScriptRoot "drivers\chromedriver.exe"

if ($DownloadChromeDriver) {

    $ChromePaths = @(
        "$env:ProgramFiles\Google\Chrome\Application\chrome.exe"
        "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe"
        "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
    )

    $ChromePath = $ChromePaths |
        Where-Object { Test-Path $_ } |
        Select-Object -First 1

    if (-not $ChromePath) {
        throw "Google Chrome installation not found."
    }

    $ChromeVersion = (Get-Item $ChromePath).VersionInfo.ProductVersion

    Write-Host "Chrome version: $ChromeVersion"

    $Build = (($ChromeVersion -split '\.')[0..2] -join '.')

    $ApiUrl = "https://googlechromelabs.github.io/chrome-for-testing/latest-patch-versions-per-build-with-downloads.json"

    $Data = Invoke-RestMethod -Uri $ApiUrl

    $BuildData = $Data.builds.PSObject.Properties[$Build]

    if (-not $BuildData) {
        throw "Compatible ChromeDriver build not found."
    }

    if ([Environment]::Is64BitOperatingSystem) {
        $Platform = "win64"
    } else {
        $Platform = "win32"
    }

    $Download = $BuildData.Value.downloads.chromedriver |
        Where-Object { $_.platform -eq $Platform } |
        Select-Object -First 1

    if (-not $Download) {
        throw "ChromeDriver download unavailable."
    }

    $TempFolder = Join-Path $env:TEMP (
        "hrm-driver-" + [guid]::NewGuid()
    )

    New-Item -ItemType Directory -Path $TempFolder |
        Out-Null

    try {

        $ZipPath = Join-Path $TempFolder "chromedriver.zip"

        Write-Host "Downloading compatible ChromeDriver..."

        Invoke-WebRequest `
            -Uri $Download.url `
            -OutFile $ZipPath `
            -UseBasicParsing

        Expand-Archive `
            -Path $ZipPath `
            -DestinationPath $TempFolder `
            -Force

        $ExtractedDriver = Get-ChildItem `
            -Path $TempFolder `
            -Filter chromedriver.exe `
            -Recurse |
            Select-Object -First 1

        if (-not $ExtractedDriver) {
            throw "ChromeDriver extraction failed."
        }

        Copy-Item `
            -Path "$($ExtractedDriver.DirectoryName)\*" `
            -Destination ".\drivers" `
            -Force

        Write-Host "ChromeDriver downloaded."

    } finally {

        Remove-Item $TempFolder -Recurse -Force
    }
}

if (Test-Path $DriverPath) {

    & $DriverPath --version

    if ($LASTEXITCODE -ne 0) {
        throw "ChromeDriver execution failed. Check system permissions."
    }

    Write-Host "Local ChromeDriver available."

} else {

    Write-Host "Selenium Manager will manage ChromeDriver."

    Write-Host "If required, run setup with -DownloadChromeDriver."
}

# Step 7: Verify Python syntax

Write-Host "`n[7/7] Checking project syntax..."

& $Python -m compileall -q app

if ($LASTEXITCODE -ne 0) {
    throw "Python syntax verification failed."
}

Write-Host "`n========================================"
Write-Host " Setup completed successfully!" -ForegroundColor Green
Write-Host "========================================"