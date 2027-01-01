import sys
import pygame

from src.config import Config
from src.engine import Engine


def main() -> None:
    """Load configuration and start the game."""

    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return

    filename = sys.argv[1]

    if not filename.lower().endswith(".json"):
        print("Error: Configuration file must have a .json extension.")
        return

    try:
        config = Config(filename)

        if not config.data:
            return

        engine = Engine(config)
        engine.run()

    except (ValueError, KeyError, OSError, pygame.error) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
