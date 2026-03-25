$ErrorActionPreference = "Stop"

$root = Resolve-Path "$PSScriptRoot\.."
Set-Location $root

python -m pip install -r requirements.txt

python -m PyInstaller `
  --noconfirm `
  --clean `
  --name NitroTypeTyper `
  --onefile `
  nitro-ai.py

Write-Host "Build complete: dist/NitroTypeTyper.exe"
