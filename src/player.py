from src.maze import Maze


class Player:
    """Manage player position and movement."""

    def __init__(self, maze: Maze) -> None:
        """Initialize player inside the maze."""
        self.maze = maze  # use to access method

        self.x, self.y = self.find_spawn()
        # player current movement
        self.direction: int | None = None
        self.next_direction: int | None = None

    def is_valid_spawn(self, x: int, y: int) -> bool:
        """Check whether the player can spawn at a cell."""

        if not self.maze.is_valid_cell(x, y):
            return False

        if not self.maze.get_neighbors(x, y):
            return False

        return True

    def find_spawn(self) -> tuple[int, int]:
        """Find the nearest valid cell to the maze center."""

        center_x = self.maze.width // 2
        center_y = self.maze.height // 2

        if self.is_valid_spawn(center_x, center_y):
            return center_x, center_y

        best_position: tuple[int, int] | None = None
        best_distance = float("inf")

        for y in range(self.maze.height):
            for x in range(self.maze.width):

                if not self.is_valid_spawn(x, y):
                    continue

                distance = abs(x - center_x) + abs(y - center_y)

                if distance < best_distance:
                    best_distance = distance
                    best_position = (x, y)

        if best_position is None:
            raise ValueError("No valid spawn position found.")

        return best_position


