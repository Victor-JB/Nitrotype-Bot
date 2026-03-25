import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from nitrobot.image_processing import extract_typing_text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Test OCR extraction for Nitro Type text box"
    )
    parser.add_argument("image", help="Path to a cropped screenshot image")
    args = parser.parse_args()

    image_path = Path(args.image)
    print(extract_typing_text(image_path))
