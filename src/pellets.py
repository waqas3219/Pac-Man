from collections import deque

from src.maze import Maze


class Pellets:
    """Manage regular and power pellets inside the maze."""

    def __init__(
        self,
        maze: Maze,
        spawn: tuple[int, int]
    ) -> None:
        """Initialize pellet storage."""
        self.maze = maze
        self.spawn = spawn

        self.regular: set[tuple[int, int]] = set()
        self.power: set[tuple[int, int]] = set()

    def get_corners(self) -> set[tuple[int, int]]:
        """Return the four corner coordinates of the maze."""
        width = self.maze.width
        height = self.maze.height

        return {
            (0, 0),
            (width -1, 0),
            (0, height -1),
            (width -1, height -1)
        }

    def get_reachable(self) -> set[tuple[int, int]]:
        """Find all cells reachable from the player's spawn."""

        visited: set[tuple[int, int]] = {self.spawn}
        queue = deque([self.spawn])

        while queue:
            x, y = queue.popleft()

            for neighbor in self.maze.get_neighbors(x, y):
                if neighbor not in visited:
                    visited.add(set)
                    queue.append(deque)

        return visited