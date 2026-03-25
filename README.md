# Nitro Type OCR Typer

This project watches the Nitro Type text box, reads the highlighted text with OCR, and types it automatically with optional human-like typos.

## What this app does (simple)
- Captures a fixed screen region where the Nitro Type typing panel appears.
- Uses OCR (Tesseract) to read text from that image.
- Types the detected text into the active window.
- Lets you toggle run/pause with the **Option/Alt** key.
- Auto-pauses when no text is detected.
- Saves captured frames into a timestamped folder for each run.

## Project structure
- `nitro-ai.py` → main launcher/driver script.
- `nitrobot/runner.py` → runtime loop + key listener.
- `nitrobot/image_processing.py` → OCR and mask processing.
- `nitrobot/typing_engine.py` → typing behavior and typo simulation.
- `nitrobot/auto_crop.py` → white typing panel detection helpers.
- `testing/` → isolated test scripts.
- `packaging/` → build scripts for shipping.

## If you are non-technical: easiest way to run

### Option A: Use a built app from your friend (recommended)
Ask your friend for:
- **Windows**: `NitroTypeTyper.exe`
- **macOS**: `NitroTypeTyper` or a `.dmg`

Then:
1. Install **Tesseract OCR** (required):
   - macOS: open Terminal and run: `brew install tesseract`
   - Windows: install Tesseract and make sure it is added to your `PATH`.
2. Give the app permissions:
   - macOS: **System Settings → Privacy & Security → Accessibility** (allow keyboard control) and **Screen Recording** (allow screen capture).
   - Windows: allow the app when prompted.
3. Open Nitro Type in your browser and start a race.
4. Run the app.
5. Press **Option/Alt** to start/pause.
6. Press **Esc** to exit.

## Developer setup (run from source)

### 1) Install Python dependencies
From the project folder:
```bash
python3 -m pip install -r requirements.txt
```

### 2) Install Tesseract
- macOS: `brew install tesseract`
- Windows: install Tesseract and add it to `PATH`.

### 3) Configure capture region
Edit `TEXT_BOX` in `nitro-ai.py` to match your screen:
```python
TEXT_BOX = {"top": 728, "left": 550, "width": 570, "height": 140}
```

### 4) Run
```bash
python3 nitro-ai.py
```

## How to test utilities
- Auto-crop panel detection:
  ```bash
  python3 testing/test_auto_crop.py screenshot.png --debug-out debug/detected_typing_panel.png
  ```
- OCR test on a cropped image:
  ```bash
  python3 testing/test_processing.py test_red_cropped.png
  ```

## Build for sharing

### macOS
```bash
bash packaging/build_mac.sh
```
Output binary: `dist/NitroTypeTyper`

### Windows (PowerShell)
```powershell
./packaging/build_windows.ps1
```
Output binary: `dist/NitroTypeTyper.exe`

For optional DMG packaging, see `packaging/RELEASE.md`.

## Troubleshooting (non-technical)
- **Nothing types**: make sure the Nitro Type browser window is focused.
- **Instant pause with “No text detected”**: your `TEXT_BOX` coordinates are wrong for your screen; adjust in `nitro-ai.py`.
- **Permission errors on macOS**: grant Accessibility + Screen Recording permissions.
- **Tesseract error**: install Tesseract and restart terminal/app.
- **Typing speed weird**: check values in `nitro-ai.py` (`error_rate`, `min_delay`, `max_delay`).

## Safety and fair-use note
Use this responsibly and in accordance with the game/platform rules.
