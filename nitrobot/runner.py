import os
import threading
import time
from datetime import datetime
from pathlib import Path

import cv2
import mss
import numpy as np
from pynput import keyboard

from .image_processing import (
    ensure_tesseract_available,
    extract_typing_text_from_memory,
)
from .typing_engine import type_with_human_errors


class NitroTypeDriver:
    def __init__(
        self,
        text_box,
        screenshot_root="screenshots",
        error_rate=0.02,
        min_delay=0.03,
        max_delay=0.09,
        idle_poll_delay=0.03,
    ):
        self.text_box = text_box
        self.screenshot_root = Path(screenshot_root)
        self.error_rate = error_rate
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.idle_poll_delay = idle_poll_delay

        self.keyboard_controller = keyboard.Controller()
        self.active_event = threading.Event()
        self.exit_event = threading.Event()
        self.run_screenshot_dir = None

        self._worker = None
        self._listener = None

    def _capture_and_type_loop(self):
        capture_index = 0

        with mss.mss() as sct:
            while not self.exit_event.is_set():
                if not self.active_event.is_set():
                    time.sleep(self.idle_poll_delay)
                    continue

                sct_img = sct.grab(self.text_box)
                img = np.array(sct_img)
                img_bgr = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

                if self.run_screenshot_dir is not None:
                    capture_index += 1
                    screenshot_path = (
                        self.run_screenshot_dir / f"capture_{capture_index:06d}.png"
                    )
                    cv2.imwrite(str(screenshot_path), img_bgr)

                extracted_text = extract_typing_text_from_memory(img_bgr)

                if extracted_text and self.active_event.is_set():
                    print(f"[+] Text successfully extracted:\n> {extracted_text}")
                    type_with_human_errors(
                        extracted_text,
                        keyboard_controller=self.keyboard_controller,
                        active_event=self.active_event,
                        exit_event=self.exit_event,
                        error_rate=self.error_rate,
                        min_delay=self.min_delay,
                        max_delay=self.max_delay,
                    )
                else:
                    if self.active_event.is_set():
                        self.active_event.clear()
                        print(
                            "[-] No text detected. Auto-paused. Press Option/Alt to resume."
                        )
                    time.sleep(self.idle_poll_delay)

    def _on_press(self, key):
        try:
            if key == keyboard.Key.alt:
                if self.active_event.is_set():
                    self.active_event.clear()
                    print("\n[||] Paused (Option/Alt).")
                else:
                    self.active_event.set()
                    print("\n[>] Running (Option/Alt).")

            elif key == keyboard.Key.esc:
                print("\n[!] 'esc' pressed. Exiting script.")
                self.exit_event.set()
                self.active_event.clear()
                os._exit(0)
        except AttributeError:
            pass

    def _prepare_screenshot_dir(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.run_screenshot_dir = self.screenshot_root / f"round_{timestamp}"
        self.run_screenshot_dir.mkdir(parents=True, exist_ok=True)

    def run(self):
        ensure_tesseract_available()
        self._prepare_screenshot_dir()

        print("========================================")
        print("Screen Capture & OCR Tool - Ready")
        print("Press 'Option' (Mac) / 'Alt' (Win) to toggle run/pause.")
        print("Press 'esc' to Exit.")
        print(f"Saving screenshots to: {self.run_screenshot_dir}")
        print("========================================")

        self._worker = threading.Thread(target=self._capture_and_type_loop, daemon=True)
        self._worker.start()

        with keyboard.Listener(on_press=self._on_press) as listener:
            self._listener = listener
            listener.join()

        self._worker.join(timeout=1)
