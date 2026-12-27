import time

import pygame

from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.player import Player
from src.renderer import Renderer
from src.pellets import Pellets


KEY_MAP: dict[int, int] = {
    pygame.K_UP: NORTH,
    pygame.K_DOWN: SOUTH,
    pygame.K_LEFT: WEST,
    pygame.K_RIGHT: EAST
}

TARGET_FPS = 60
FRAME_DURATION = 1.0 / TARGET_FPS


def main() -> None:
    """Test maze rendering and continuous player movement."""
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    try:
        player = Player(maze)
    except ValueError as error:
        print(f"Error: {error}")
        return

    pellets = Pellets(maze, (player.x, player.y))
    pellets.generate()
    renderer = Renderer(900, 700)

    try:
        renderer.build_maze_surface(maze)

        running = True
        previous_time = time.perf_counter()

        while running:
            # Calculate elapsed time between frames.
            current_time = time.perf_counter()
            delta_time = current_time - previous_time
            previous_time = current_time

            # Prevent excessive movement after long delays.
            delta_time = min(delta_time, 0.25)

            # Process keyboard and window events.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key in KEY_MAP:
                        player.request_direction(KEY_MAP[event.key])

            if not running:
                break

            # Update player movement.
            player.update(delta_time)

            # Render the maze and player.
            renderer.display_maze()
            renderer.draw_player(player)
            renderer.update()

            # Limit the frame rate.
            frame_time = time.perf_counter() - current_time
            remaining_time = FRAME_DURATION - frame_time

            if remaining_time > 0:
                time.sleep(remaining_time)

    finally:
        renderer.close()


if __name__ == "__main__":
    main()
