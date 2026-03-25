import argparse
from pathlib import Path
import sys

import cv2

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from nitrobot.auto_crop import (
    detect_typing_box_from_image,
    render_detection_debug_image,
)


def run_detection_test(image_path, debug_out=None, show=False):
    image_path = Path(image_path)
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    box = detect_typing_box_from_image(img)

    if box is None:
        print("No typing panel detected.")
        return None

    debug_image = render_detection_debug_image(img, box)

    print("Detected TEXT_BOX coordinates:")
    print(box)

    if debug_out:
        debug_out = Path(debug_out)
        debug_out.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(debug_out), debug_image)
        print(f"Saved debug image: {debug_out}")

    if show:
        cv2.imshow("Typing Panel Detection", debug_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    return box


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Detect Nitro Type white typing panel")
    parser.add_argument("image", help="Path to a full screenshot image")
    parser.add_argument(
        "--debug-out",
        default="debug/detected_typing_panel.png",
        help="Path to save a debug image with the detected box",
    )
    parser.add_argument(
        "--show", action="store_true", help="Show detection result in a window"
    )
    args = parser.parse_args()

    run_detection_test(args.image, debug_out=args.debug_out, show=args.show)
