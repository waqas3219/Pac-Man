import pygame

from src.maze import Maze
from src.renderer import Renderer


def main() -> None:
    """Display a dynamically sized and centered maze."""
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    renderer = Renderer(900, 700)
    renderer.calculate_layout(maze)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        renderer.clear()
        renderer.draw_maze(maze)
        renderer.update()

    renderer.close()

def grid_to_pixel(self, x: int, y: int) -> tuple[int, int]:
    """Convert grid coordinates to pixel coordinates."""

    px = ...
    py = ...

    return px, py


if __name__ == "__main__":
    main()