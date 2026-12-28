from src.maze import Maze, DIRECTIONS


class Player:
    """Manage player position and movement."""

    def __init__(self, maze: Maze) -> None:
        """Initialize player inside the maze."""
        self.maze = maze  # use to access method

        self.spawn_x, self.spawn_y = self.find_spawn()

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        # player current movement
        self.direction: int | None = None
        self.next_direction: int | None = None

        self.move_interval = 0.2
        self.move_timer = 0.0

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

    def request_direction(self, direction: int) -> None:
        """Store a direction and start movement when stationary."""
        if direction not in DIRECTIONS:
            return

        self.next_direction = direction

        if self.direction is None:
            self.move_timer = 0.0
            self.move()
            
    def move(self) -> bool:
        """Move the player one cell if possible."""
        self.previous_x = self.x
        self.previous_y = self.y

        if self.next_direction is not None:
            if self.maze.can_move(
                self.x, self.y, self.next_direction
            ):
                self.direction = self.next_direction
                self.next_direction = None

        if self.direction is None:
            return False

        if not self.maze.can_move(
            self.x, self.y, self.direction
        ):
            self.direction = None
            return False

        dx, dy = DIRECTIONS[self.direction]

        self.x += dx
        self.y += dy        

        return True

    def update(
        self,
        delta_time: float
    ) -> list[tuple[int, int]]:
        """Update movement and return reached cells."""

        reached: list[tuple[int, int]] = []

        if self.direction is None:
            return reached

        self.move_timer += delta_time

        while self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval

            reached.append((self.x, self.y))

            if not self.move():
                self.move_timer = 0.0
                break

        return reached
    
    def get_render_position(self) -> tuple[float, float]:
        """Calculate the interpolated player position."""

        progress = self.move_timer / self.move_interval

        render_x = self.previous_x + (self.x - self.previous_x) * progress
        render_y = self.previous_y + (self.y - self.previous_y) * progress

        return render_x, render_y

    def reset(self) -> None:
        """Reset player position and movement after losing a life."""

        self.x = self.spawn_x
        self.y = self.spawn_y

        self.previous_x = self.x
        self.previous_y = self.y

        self.direction = None
        self.next_direction = None

        self.move_timer = 0.0


