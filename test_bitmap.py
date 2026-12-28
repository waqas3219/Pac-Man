from src.bitmap import FONT


def main() -> None:
    """Display bitmap characters in the terminal."""

    for character, pattern in FONT.items():
        print(f"Character: {character}")

        for row in pattern:
            print(row.replace("1", "█").replace("0", " "))

        print()


if __name__ == "__main__":
    main()