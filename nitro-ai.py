from nitrobot.runner import NitroTypeDriver


TEXT_BOX = {"top": 728, "left": 550, "width": 570, "height": 140}


def main():
    driver = NitroTypeDriver(
        text_box=TEXT_BOX,
        error_rate=0.02,
        min_delay=0.03,
        max_delay=0.09,
    )
    driver.run()


if __name__ == "__main__":
    main()
