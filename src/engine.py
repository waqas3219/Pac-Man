import pygame

from src.config import Config
from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.player import Player
from src.pellets import Pellets
from src.renderer import Renderer

KEY_MAP: dict[int, int] = {
    pygame.K_UP: NORTH,
    pygame.K_DOWN: SOUTH,
    pygame.K_LEFT: WEST,
    pygame.K_RIGHT: EAST
}

class Engine:
    """Manage game logic, state and execution."""

    def __init__(self, config: Config) -> None:
        """Initialize the game using configuration values."""

        self.config = config

        self.score = 0
        self.lives = config.data["lives"]

        self.level_duration = float(
            config.data["level_max_time"]
        )

        self.running = False
        self.game_over = False

        self.renderer = Renderer(900, 700)

        self.load_level(1)

    def load_level(self, level_number: int) -> None:
        """Load a level from the configuration."""

        levels = self.config.data["levels"]

        if level_number < 1 or level_number > len(levels):
            raise ValueError("Invalid level number.")

        level = levels[level_number - 1]

        maze = Maze(
            level["width"],
            level["height"],
            self.config.data["seed"]
        )

        if not maze.generate():
            raise ValueError("Maze generation failed.")

        player = Player(maze)

        pellets = Pellets(
            maze,
            (player.x, player.y)
        )

        pellets.generate()

        self.current_level = level_number
        self.maze = maze
        self.player = player
        self.pellets = pellets

        self.remaining_time = self.level_duration

        self.renderer.build_maze_surface(self.maze)

    def lose_life(self) -> None:
        """Remove one life and reset the player."""

        self.lives -= 1

        if self.lives <= 0:
            self.game_over = True
            self.running = False
            return

        self.player.reset()
        self.remaining_time = self.level_duration

    def handle_events(self) -> None:
        """Handle keyboard input and window events."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif event.key in KEY_MAP:
                    self.player.request_direction(...)