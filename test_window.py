import time

import pygame

from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.player import Player
from src.renderer import Renderer


KEY_MAP: dict[int, int] = {
    pygame.K_UP: NORTH,
    pygame.K_DOWN: SOUTH,
    pygame.K_LEFT: WEST,
    pygame.K_RIGHT: EAST
}


def main() -> None:
    """Test continuous player movement."""
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    try:
        player = Player(maze)
    except ValueError as error:
        print(f"Error: {error}")
        return

    renderer = Renderer(900, 700)

    try:
        renderer.build_maze_surface(maze)

        running = True
        previous_time = time.perf_counter()

        while running:
            current_time = time.perf_counter()
            delta_time = current_time - previous_time
            previous_time = current_time

            delta_time = min(delta_time, 0.25)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key in KEY_MAP:
                        player.request_direction(KEY_MAP[event.key])

            player.update(delta_time)

            renderer.display_maze()
            renderer.draw_player(player)
            renderer.update()

    finally:
        renderer.close()


if __name__ == "__main__":
    main()