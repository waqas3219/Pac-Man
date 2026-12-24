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

    def generate(self) -> bool:
        """Generate the maze using the external package."""
        self.grid = []

        try:
            generator = MazeGenerator(
                size=(self.width, self.height),
                perfect=False,
                seed=self.seed
            )
            self.grid = generator.maze

            if not self.grid:
                print("Error: Generated maze is empty.")
                return False

            return True

        except Exception as error:
            print(f"Error: Maze generation failed: {error}")
            return False