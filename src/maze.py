from mazegenerator import MazeGenerator



class Maze:
    """Manage maze generation and wall information."""

    def __init__(
        self,
        width: int,
        height: int,
        seed: int
    ) -> None:
        """Initialize maze dimensions and seed."""
        self.width = width
        self.height = height
        self.seed = seed
        self.grid: list[list[int]] = []

    def generate(self) -> None:
        """Generate the maze using the external package."""
        generator = MazeGenerator(
            size=(self.width, self.height),
            perfect=False,
            seed=self.seed
        )

        self.grid = generator.maze