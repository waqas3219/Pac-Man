from mazegenerator import MazeGenerator  # type: ignore[import-untyped]

NORTH = 1 
EAST = 2
SOUTH = 4
WEST = 8


DIRECTIONS: dict[int, tuple[int, int]] = {
    NORTH: (0, -1),
    EAST: (1, 0),
    SOUTH: (0, 1),
    WEST: (-1, 0)
}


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

    def has_wall(
        self,
        x: int,
        y: int,
        direction: int
    ) -> bool:
        """Check if a cell has a wall in the given direction."""
        if not self.is_valid_cell(x, y):
            return True

        if direction not in (NORTH, EAST, SOUTH, WEST):
            raise ValueError("Invalid direction. Must be NORTH, EAST, SOUTH, or WEST.")

        cell = self.grid[y][x]
        return bool(cell & direction)

    def is_valid_cell(self, x: int, y: int) -> bool:
        """Check if the given coordinates are within the maze bounds."""
        return (
            0 <= y < len(self.grid) 
            and 0 <= x < len(self.grid[y])
        )

    def can_move(
        self,
        x: int,
        y: int,
        direction: int
    ) -> bool:
        """Check if movement is possible in the given direction."""
        if direction not in DIRECTIONS:
            return False

        if self.has_wall(x, y, direction):
            return False
        dx, dy = DIRECTIONS[direction]

        new_x = x + dx
        new_y = y + dy

        return self.is_valid_cell(new_x, new_y)            
       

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

    def get_neighbors(
        self,
        x: int,
        y: int
    ) -> list[tuple[int, int]]:
        """Get valid neighboring cells that can be moved to."""
        neighbors: list[tuple[int, int]] = []

        for direction, (dx, dy) in DIRECTIONS.items():
            if self.can_move(x, y, direction):
                new_x = x + dx
                new_y = y + dy
                neighbors.append((new_x, new_y))

        return neighbors