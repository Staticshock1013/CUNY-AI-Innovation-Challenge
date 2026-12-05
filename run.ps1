# CUNY ClubHub local launcher
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

function Assert-PythonVersion {
    param([string]$PythonExe)
    & $PythonExe -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)"
    if ($LASTEXITCODE -ne 0) {
        throw "ClubHub requires Python 3.11+ (3.12 recommended). Install from https://www.python.org/downloads/ and recreate .venv."
    }
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    Write-Host "Checking system Python..."
    Assert-PythonVersion "python"
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

Assert-PythonVersion $python

& $python -c "import flask" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing dependencies..."
    & $python -m pip install --upgrade pip
    & $python -m pip install -r requirements.txt
}

& $python -c "import waitress" 2>$null
if ($LASTEXITCODE -ne 0) {
    throw "Waitress is missing. Reinstall with: .\.venv\Scripts\python.exe -m pip install -r requirements.txt"
}

$tesseract = "C:\Program Files\Tesseract-OCR\tesseract.exe"
if (-not $env:TESSERACT_CMD -and (Test-Path $tesseract)) {
    $env:TESSERACT_CMD = $tesseract
}
if (-not $env:TESSERACT_CMD -and -not (Get-Command tesseract -ErrorAction SilentlyContinue)) {
    Write-Warning "Tesseract OCR was not found, so flyer extraction will be unavailable. Install it from https://github.com/UB-Mannheim/tesseract/wiki"
}

$port = if ($env:PORT) { $env:PORT } else { "5000" }
Write-Host "Starting CUNY ClubHub at http://localhost:$port"
Start-Process "http://localhost:$port" | Out-Null
& (Join-Path $PSScriptRoot ".venv\Scripts\waitress-serve.exe") --listen="127.0.0.1:$port" wsgi:app
