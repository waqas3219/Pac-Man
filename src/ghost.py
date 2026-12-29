from src.maze import Maze, DIRECTIONS


class Ghost:
    """Manage enemy position and movement."""

    def __init__(
        self,
        maze: Maze,
        spawn: tuple[int, int],
        color: tuple[int, int, int]
    ) -> None:
        """Initialize an enemy inside the maze."""

        self.maze = maze
        self.color = color

        self.spawn_x, self.spawn_y = spawn

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        self.direction: int | None = None

        self.move_interval = 0.3
        self.move_timer = 0.0

    def reset(self) -> None:
        """Reset the enemy to its original spawn position."""

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        self.direction = None

        self.move_timer = 0.0

    def get_possible_moves(self) -> list[int]:
        """Return all possible movement directions."""

        available: list[int] = []

        for direction in DIRECTIONS:
            if self.maze.can_move(self.x, self.y, direction):
                available.append(direction)

        return available