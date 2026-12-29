import random

from src.maze import Maze, DIRECTIONS, NORTH, EAST, SOUTH, WEST


OPPOSITE: dict[int, int] = {
    NORTH: SOUTH,
    SOUTH: NORTH,
    EAST: WEST,
    WEST: EAST
}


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

    def choose_direction(self) -> int | None:
        """Choose a random direction while avoiding reversal."""

        available = self.get_possible_moves()

        if not available:
            return None

        if self.direction is not None:
            opposite = OPPOSITE[self.direction]

            if len(available) > 1 and opposite in available:
                available.remove(opposite)

        return random.choice(available)

    def move(self) -> bool:
        """Move the ghost one cell automatically."""

        self.previous_x = self.x
        self.previous_y = self.y

        direction = self.choose_direction()

        if direction is None:
            self.direction = None
            return False

        self.direction = direction

        dx, dy = DIRECTIONS[self.direction]

        self.x += dx
        self.y += dy

        return True

    def update(self, delta_time: float) -> None:
        """Update automatic ghost movement."""

        if self.direction is None:
            if not self.move():
                return

        self.move_timer += delta_time

        while self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval

            if not self.move():
                self.move_timer = 0.0
                break

    def get_render_position(self) -> tuple[float, float]:
        """Calculate the interpolated ghost position."""

        progress = self.move_timer / self.move_interval

        render_x = self.previous_x + (self.x - self.previous_x) * progress
        render_y = self.previous_y + (self.y - self.previous_y) * progress

        return render_x, render_y
