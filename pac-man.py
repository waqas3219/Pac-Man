import sys

from src.config import Config

def main() -> None:
    """application starting"""
    if len(sys.argv) != 2:
        print("Usage: python3 pac-man.py config.json")
        return

    filename = sys.argv[1]
    
    config = Config(filename)

    print("Lives:", config.data["lives"])
    print("Seed:", config.data["seed"])
    print("Level maximum time:", config.data["level_max_time"])
    print("Number of levels:", len(config.data["levels"]))
    #print("First level:", config.data["levels"][0])
    #print("First level width:", config.data["levels"][0]["width"])
    #print("First level height:", config.data["levels"][0]["height"])
    for level in config.data["levels"]:
        print("Width", level["width"])
        print("Height", level["height"])

if __name__ == "__main__":
    main()