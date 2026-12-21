import sys

from src.config import Config

def main() -> None:
    """application starting"""
    if len(sys.argv) != 2:
        print("Please Use: python3 pac-main.py config.json")
        return

    filename = sys.argv[1]
    
    config = Config(filename)

    print(config.data)

if __name__ == "__main__":
    main()