import sys

from src.config import Config

def main() -> None:
    """application starting"""
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return

    filename = sys.argv[1]
    
    config = Config(filename)

    if not config.data:
        return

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