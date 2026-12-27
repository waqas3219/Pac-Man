from src.maze import Maze


class Collectibles:
    """Manage collectible positions inside the maze."""

    def __init__(
        self,
        maze: Maze,
        spawn: tuple[int, int]
    ) -> None:
        """Initialize collectible storage."""
        self.maze = maze
        self.spawn = spawn

        self.regular: set[tuple[int, int]] = set()
        self.power: set[tuple[int, int]] = set()