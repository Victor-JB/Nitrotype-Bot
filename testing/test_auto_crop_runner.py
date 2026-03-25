from testing.test_auto_crop import run_detection_test


if __name__ == "__main__":
    run_detection_test(
        "screenshot.png", debug_out="debug/detected_typing_panel.png", show=False
    )
