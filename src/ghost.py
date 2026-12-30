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
        """Initialize a ghost inside the maze."""

        self.maze = maze
        self.color = color

        self.spawn_x, self.spawn_y = spawn

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        self.direction: int | None = None
        self.distances: dict[tuple[int, int], int] = {}

        self.move_interval = 0.3
        self.move_timer = 0.0

        self.state = "normal"

        self.frightened_duration = 8.0
        self.frightened_timer = 0.0

        self.respawn_duration = 5.0
        self.respawn_timer = 0.0

        self.frightened_color = (100, 150, 255)

    def reset(self) -> None:
        """Reset the ghost to its original spawn position."""

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        self.direction = None
        self.move_timer = 0.0

        self.state = "normal"
        self.frightened_timer = 0.0
        self.respawn_timer = 0.0

    def frighten(self) -> None:
        """Make the ghost temporarily edible."""

        if self.state == "eaten":
            return

        self.state = "frightened"
        self.frightened_timer = self.frightened_duration

    def eat(self) -> None:
        """Temporarily remove an eaten ghost."""

        if self.state != "frightened":
            return

        self.state = "eaten"
        self.respawn_timer = self.respawn_duration
        self.frightened_timer = 0.0

        self.direction = None
        self.move_timer = 0.0        

    def get_possible_moves(self) -> list[int]:
        """Return all possible movement directions."""

        available: list[int] = []

        for direction in DIRECTIONS:
            if self.maze.can_move(self.x, self.y, direction):
                available.append(direction)

        return available

    def chase_player(
        self,
        distances: dict[tuple[int, int], int]
    ) -> int | None:
        """Choose the shortest available route to the player."""

        available = self.get_possible_moves()

        if not available:
            return None

        best_direction: int | None = None
        best_distance = float("inf")

        for direction in available:
            dx, dy = DIRECTIONS[direction]

            new_x = self.x + dx
            new_y = self.y + dy

            position = (new_x, new_y)

            if position not in distances:
                continue

            distance = distances[position]

            if distance < best_distance:
                best_distance = distance
                best_direction = direction

        return best_direction

    def flee_player(
        self,
        distances: dict[tuple[int, int], int]
    ) -> int | None:
        """Choose a direction away from the player."""

        available = self.get_possible_moves()

        if not available:
            return None

        best_direction: int | None = None
        best_distance = float("-inf")

        for direction in available:
            dx, dy = DIRECTIONS[direction]

            new_x = self.x + dx
            new_y = self.y + dy

            position = (new_x, new_y)

            if position not in distances:
                continue

            distance = distances[position]

            if distance > best_distance:
                best_distance = distance
                best_direction = direction

        return best_direction

    def choose_direction(self) -> int | None:
        """Choose movement according to the ghost's state."""

        if self.state == "eaten":
            return None

        if self.distances:
            if self.state == "frightened":
                direction = self.flee_player(self.distances)
            else:
                direction = self.chase_player(self.distances)

            if direction is not None:
                return direction

        # Fall back to random movement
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
        """Update ghost state, timers and movement."""

        # Handle eaten ghosts
        if self.state == "eaten":
            self.respawn_timer = max(
                0.0, self.respawn_timer - delta_time
            )

            if self.respawn_timer <= 0:
                self.reset()

            return

        # Handle frightened ghosts
        if self.state == "frightened":
            self.frightened_timer = max(
                0.0, self.frightened_timer - delta_time
            )

            if self.frightened_timer <= 0:
                self.state = "normal"

        # Handle automatic movement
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
