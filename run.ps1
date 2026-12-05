# CUNY ClubHub local launcher
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
    & $python -m pip install --upgrade pip
    & $python -m pip install -r requirements.txt
}

$tesseract = "C:\Program Files\Tesseract-OCR\tesseract.exe"
if (-not $env:TESSERACT_CMD -and (Test-Path $tesseract)) {
    $env:TESSERACT_CMD = $tesseract
}
if (-not $env:TESSERACT_CMD -and -not (Get-Command tesseract -ErrorAction SilentlyContinue)) {
    Write-Warning "Tesseract OCR was not found, so flyer extraction will be unavailable. Install it from https://github.com/UB-Mannheim/tesseract/wiki"
}

Write-Host "Starting CUNY ClubHub at http://localhost:5000"
Start-Process "http://localhost:5000" | Out-Null
& (Join-Path $PSScriptRoot ".venv\Scripts\waitress-serve.exe") --listen=127.0.0.1:5000 wsgi:app
