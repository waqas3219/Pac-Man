from mazegenerator import MazeGenerator


class Maze:
    """below is wall info and cell info for maze"""
    def __init__(
        self, 
        width: int, 
        height: int,
        seed: int
        ) -> None:
        """Initialize maze the given width and height and seeds."""
        self.width = width
        self.height = height
        self.seed = 1
        self.grid: list[list[int]] = []