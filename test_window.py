import time

import pygame
import math
import time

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


def get_pellet_score(pellet_type: str | None) -> int:
    """Return points awarded for a collected pellet."""

    if pellet_type == "regular":
        return 10

    if pellet_type == "power":
        return 50

    return 0


def main() -> None:
    """Test player movement, pellet collection and scoring."""

    # Generate the maze
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    # Initialize the player
    try:
        player = Player(maze)
    except ValueError as error:
        print(f"Error: {error}")
        return

    # Generate pellets
    pellets = Pellets(maze, (player.x, player.y))
    pellets.generate()

    # Initialize score
    score = 0
    lives = 3
    level = 1

    level_duration = 5.0
    remaining_time = level_duration

    # Create the graphical window
    renderer = Renderer(900, 700)

    try:
        renderer.build_maze_surface(maze)

        running = True
        previous_time = time.perf_counter()

        while running:
            # Calculate elapsed time
            current_time = time.perf_counter()
            delta_time = current_time - previous_time
            previous_time = current_time

            delta_time = min(delta_time, 0.25)
            remaining_time = max(
                0.0, remaining_time - delta_time
            )

            if remaining_time <= 0:
                lives -= 1

                print(f"Time expired! Lives remaining: {lives}")

                if lives <= 0:
                    print("GAME OVER")
                    print(f"Final score: {score}")
                    break

                player.reset()
                remaining_time = level_duration

            # Handle keyboard and window events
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

            # Update player movement
            reached = player.update(delta_time)

            # Collect pellets and update score
            for x, y in reached:
                pellet_type = pellets.collect(x, y)

                if pellet_type is not None:
                    score += get_pellet_score(pellet_type)

                    print(
                        f"Collected: {pellet_type} | "
                        f"Score: {score} | "
                        f"Remaining: {pellets.remaining()}"
                    )

            # Draw the game
            renderer.display_maze()
            renderer.draw_pellets(pellets)
            renderer.draw_player(player)

            renderer.draw_hud(
                score,
                lives,
                level,
                math.ceil(remaining_time)
            )

            renderer.update()

            # Limit frame rate to approximately 60 FPS
            frame_time = time.perf_counter() - current_time
            sleep_time = (1 / 60) - frame_time

            if sleep_time > 0:
                time.sleep(sleep_time)

    finally:
        renderer.close()


if __name__ == "__main__":
    main()