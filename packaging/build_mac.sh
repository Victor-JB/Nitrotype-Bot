#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

python3 -m pip install -r requirements.txt

python3 -m PyInstaller \
  --noconfirm \
  --clean \
  --name NitroTypeTyper \
  --onefile \
  nitro-ai.py

echo "Build complete: dist/NitroTypeTyper"
