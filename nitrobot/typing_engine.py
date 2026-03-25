import random
import time

from pynput import keyboard


def _sleep_random(min_delay, max_delay):
    low = min(min_delay, max_delay)
    high = max(min_delay, max_delay)
    time.sleep(random.uniform(low, high))


def type_with_human_errors(
    text,
    keyboard_controller,
    active_event,
    exit_event,
    error_rate=0.02,
    min_delay=0.03,
    max_delay=0.09,
):
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    for char in text:
        if not active_event.is_set() or exit_event.is_set():
            return

        if char.isalpha() and random.random() < error_rate:
            wrong_char = random.choice(alphabet)
            while wrong_char == char.lower():
                wrong_char = random.choice(alphabet)

            keyboard_controller.type(wrong_char)
            _sleep_random(min_delay, max_delay)

            if not active_event.is_set() or exit_event.is_set():
                return

            keyboard_controller.press(keyboard.Key.backspace)
            keyboard_controller.release(keyboard.Key.backspace)
            _sleep_random(min_delay, max_delay)

        if not active_event.is_set() or exit_event.is_set():
            return

        keyboard_controller.type(char)
        _sleep_random(min_delay, max_delay)
