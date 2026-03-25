from testing.test_auto_crop import run_detection_test


if __name__ == "__main__":
    import argparse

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
