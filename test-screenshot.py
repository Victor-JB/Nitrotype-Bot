import mss
import mss.tools
import numpy as np
from pynput import keyboard
import cv2

from testing_processing import extract_typing_text_from_memory


KB_CONTROLLER = keyboard.Controller()

# Define the region of the screen to capture
# You will need to adjust these coordinates to match your specific screen
TEXT_BOX = {"top": 720, "left": 550, "width": 565, "height": 140}


def on_press(key):
    """
    Listens for the 'Option' (Mac) / 'Alt' (Win) key to trigger capture,
    or 'esc' to exit the program entirely.
    """
    try:
        if key == keyboard.Key.alt:
            print("\n[+] Option/Alt pressed. Capturing screen...")

            with mss.mss() as sct:
                # Grab the image directly into memory
                sct_img = sct.grab(TEXT_BOX)
                mss.tools.to_png(sct_img.rgb, sct_img.size, output='screenshot.png')

                # Convert to numpy array and strip the Alpha channel (BGRA to BGR)
                img = np.array(sct_img)
                img_bgr = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

                # Run the lightning-fast OCR process
                extracted_text = extract_typing_text_from_memory(img_bgr)
                print(extracted_text)

    except AttributeError:
        pass


def main():
    print("========================================")
    print("Screen Capture & OCR Tool - Ready")
    print("Press 'Option' (Mac) / 'Alt' (Win) to read.")
    print("Press 'esc' to Exit.")
    print("========================================")

    # Start the non-blocking keyboard listener
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


if __name__ == "__main__":
    main()
