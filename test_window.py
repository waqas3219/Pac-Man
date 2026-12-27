import pygame

from src.maze import Maze
from src.renderer import Renderer
from src.player import Player
from src.maze import Maze, NORTH, EAST, SOUTH, WEST

KEY_MAP: dict[int, int] = {
    pygame.K_UP: NORTH,
    pygame.K_DOWN: SOUTH,
    pygame.K_LEFT: WEST,
    pygame.K_RIGHT: EAST
}

def main() -> None:
    """Test the maze renderer and player."""
    maze = Maze(15, 15, 42)

    if not maze.generate():
        return

    # ADD YOUR PLAYER CODE HERE
    player = Player(maze)

    print("Player X:", player.x)
    print("Player Y:", player.y)
    print("Cell value:", maze.grid[player.y][player.x])
    print("Neighbors:", maze.get_neighbors(player.x, player.y))
    print("Valid spawn:", player.is_valid_spawn(player.x, player.y))
    # END OF PLAYER CODE

    renderer = Renderer(900, 700)

    try:
        renderer.build_maze_surface(maze)

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            renderer.display_maze()
            renderer.update()

    finally:
        renderer.close()


if __name__ == "__main__":
    main()