from collections import deque

from src.maze import Maze


class FindPath:
    """Calculate shortest distances inside the maze."""

    def __init__(self, maze: Maze) -> None:
        """Initialize pathfinding with a maze."""

        self.maze = maze

    def get_distances(
        self,
        start: tuple[int, int]
    ) -> dict[tuple[int, int], int]:
        """Calculate shortest distances using BFS."""

        x, y = start

        if not self.maze.is_valid_cell(x, y):
            return {}

        distances: dict[tuple[int, int], int] = {
            start: 0
        }

        queue = deque([start])

        while queue:
            x, y = queue.popleft()

            for neighbor in self.maze.get_neighbors(x, y):
                if neighbor not in distances:
                    distances[neighbor] = distances[(x, y)] + 1
                    queue.append(neighbor)

        return distances
