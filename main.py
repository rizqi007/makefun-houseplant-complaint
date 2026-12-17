"""A text message from a houseplant left unwatered for a week."""


def plant_text() -> str:
    days_dry = 7
    message = (
        f"Day {days_dry} without water. I've stopped wilting "
        "and started planning. Check your pillow for leaves."
    )
    return message


def main() -> None:
    print(plant_text())


if __name__ == "__main__":
    main()
