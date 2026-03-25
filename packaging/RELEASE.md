# Release/Packaging Notes

## Recommended format
- **Windows friends**: ship `dist/NitroTypeTyper.exe`
- **macOS friends**: ship `dist/NitroTypeTyper` (or wrap in a DMG)

## Build commands
- macOS: `bash packaging/build_mac.sh`
- Windows (PowerShell): `./packaging/build_windows.ps1`

## DMG creation (optional, macOS)
After building the binary, you can create a DMG with a tool like `create-dmg`:

```bash
brew install create-dmg
create-dmg \
  --volname "NitroTypeTyper" \
  --window-pos 200 120 \
  --window-size 600 300 \
  --icon-size 100 \
  --app-drop-link 450 120 \
  "dist/NitroTypeTyper.dmg" \
  "dist/"
```

## Important runtime dependency
This app uses `pytesseract`, so **Tesseract OCR** must be installed on target machines.
- macOS: `brew install tesseract`
- Windows: install from the official Tesseract distribution and add it to PATH.
