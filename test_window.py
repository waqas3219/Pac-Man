import pygame

from src.maze import Maze
from src.renderer import Renderer


def main() -> None:
    """Display a generated maze."""
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    renderer = Renderer(900, 700)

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


if __name__ == "__main__":
    main()