import sys

from src.config import Config
from src.maze import Maze
from src.maze import Maze, NORTH, EAST, SOUTH, WEST


def main() -> None:
    """Start the application and load its configuration."""
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return

    filename = sys.argv[1]

    if not filename.lower().endswith(".json"):
        print("Error: Configuration file must have a .json extension file.")
        return

    config = Config(filename)
    level = config.data["levels"][0]

    maze = Maze(
        width=level["width"], 
        height=level["height"], 
        seed=config.data["seed"]
    )
    if not maze.generate():
        return

    for row in maze.grid:
        print(row)

    print("Lives:", config.data["lives"])
    print("Seed:", config.data["seed"])
    print("Level maximum time:", config.data["level_max_time"])
    print("Number of levels:", len(config.data["levels"]))

    for number, level in enumerate(config.data["levels"], start=1):
        print(f"\nLevel {number}")
        print(f"Width: {level['width']}")
        print(f"Height: {level['height']}")


if __name__ == "__main__":
    main()
