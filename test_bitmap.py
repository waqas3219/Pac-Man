from src.bitmap import FONT


def display_text(text: str) -> None:
    """Display bitmap text in the terminal."""

    for row in range(7):
        line = ""

        for character in text:
            pattern = FONT[character]
            pixels = pattern[row]

            line += pixels.replace("1", "█").replace("0", " ")
            line += " "

        print(line)


def main() -> None:
    """Test bitmap words and numbers."""

    display_text("SCORE: 120")
    print()

    display_text("LIVES: 3")
    print()

    display_text("LEVEL: 1")
    print()

    display_text("TIME: 60")


if __name__ == "__main__":
    main()
