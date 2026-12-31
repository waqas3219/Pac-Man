from mazegenerator import MazeGenerator


def main() -> None:
    """Generate and display a maze."""
    generator = MazeGenerator(
        size=(15, 15),
        perfect=False,
        seed=42
    )

    grid = generator.maze

    for row in grid:
        print(row)


if __name__ == "__main__":
    main()
