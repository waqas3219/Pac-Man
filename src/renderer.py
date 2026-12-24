import pygame
from src import maze
from src.maze import Maze, NORTH, EAST, SOUTH, WEST


class Renderer:
    """Manage the graphical display."""

    def __init__(self, width: int, height: int) -> None:
        """Initialize the graphical window."""
        self.width = width
        self.height = height
        self.cell_size = 30
        self.wall_color = (50, 150, 255)

        pygame.display.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("Maze Game")

    def clear(self) -> None:
        """clear screen with background color"""
        self.screen.fill((0, 0, 50))

    def update(self) -> None:
        """Update the display."""
        pygame.display.flip()

    def close(self) -> None:
        """Close the graphical window."""
        pygame.display.quit()

    def draw_pixel(
        self,
        x: int,
        y: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw a pixel at the specified coordinates."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.screen.set_at((x, y), color)

    def draw_line(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw a horizontal or vertical line."""

        if y1 == y2:
            for x in range(min(x1, x2), max(x1, x2) + 1):
                self.draw_pixel(x, y1, color)

        elif x1 == x2:
            for y in range(min(y1, y2), max(y1, y2) + 1):
                self.draw_pixel(x1, y, color)

        def draw_cell(self, maze: Maze, x: int, y: int) -> None:
            """Draw the walls of a single maze cell."""
            px = x * self.cell_size
            py = y * self.cell_size
            size = self.cell_size

            if maze.has_wall(x, y, NORTH):
                self.draw_line(
                    px, py, px + size, py, self.wall_color
                )

            if maze.has_wall(x, y, EAST):
                self.draw_line(
                    px + size, py, px + size, py + size,
                    self.wall_color
                )

            if maze.has_wall(x, y, SOUTH):
                self.draw_line(
                    px, py + size, px + size, py + size,
                    self.wall_color
                )

            if maze.has_wall(x, y, WEST):
                self.draw_line(
                    px, py, px, py + size, self.wall_color
                )