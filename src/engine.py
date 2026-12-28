from src.config import Config
from src.maze import Maze
from src.player import Player
from src.pellets import Pellets
from src.renderer import Renderer


class Engine:
    """Manage game logic, state and execution."""

    def __init__(self, config: Config) -> None:
        """Initialize the game using configuration values."""

        self.config = config

        self.score = 0
        self.lives = config.data["lives"]
        self.current_level = 1

        self.level_duration = float(
            config.data["level_max_time"]
        )

        self.remaining_time = self.level_duration

        self.running = False
        self.game_over = False

        self.renderer = Renderer(900, 700)

        level = self.config.data["levels"][0]

        self.maze = Maze(
            level["width"],
            level["height"],
            self.config.data["seed"]
        )

        if not self.maze.generate():
            raise ValueError("Maze generation failed.")

        self.player = Player(self.maze)

        self.pellets = Pellets(
            self.maze,
            (self.player.x, self.player.y)
        )

        self.pellets.generate()