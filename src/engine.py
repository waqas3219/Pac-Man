import math
import secrets
import time

import pygame
from src.ghost import Ghost
from src.highscores import HighScores

from src.config import Config
from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.player import Player
from src.pellets import Pellets
from src.renderer import Renderer
from src.find_path import FindPath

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

        self.reset_cheats()
        self.score = 0
        self.lives = config.data["lives"]

        self.level_duration = float(
            config.data["level_max_time"]
        )

        self.running = False
        self.game_over = False
        self.victory = False

        self.state = "menu"

        self.menu_options = [
            "START GAME",
            "HIGHSCORES",
            "INSTRUCTIONS",
            "EXIT"
        ]

        self.selected_option = 0

        self.pause_options = [
            "RESUME",
            "MAIN MENU"
        ]

        self.selected_pause = 0

        self.renderer = Renderer(900, 700)

        self.player_name = ""
        self.max_name_length = 10
        self.highscores = HighScores(config.data["highscore_filename"])
        self.save_error = ""

    def reset_cheats(self) -> None:
        """Start each new game with normal rules."""
        self.invincible = False
        self.frozen = False
        self.fast = False

    def handle_cheat(self, key: int) -> None:
        """Handle evaluation shortcuts during gameplay."""
        if key == pygame.K_F1:
            self.invincible = not self.invincible
        elif key == pygame.K_F2:
            self.advance_level()
        elif key == pygame.K_F3:
            self.frozen = not self.frozen
        elif key == pygame.K_F4:
            self.lives += 1
        elif key == pygame.K_F5:
            self.fast = not self.fast

    def advance_level(self) -> None:
        """Use the same progression for a cleared or skipped level."""
        if self.current_level < len(self.config.data["levels"]):
            self.load_level(self.current_level + 1)
        else:
            self.victory = True
            self.state = "victory"

    def start_game(self) -> None:
        """Start a new game with the initial configuration."""

        self.reset_cheats()
        self.score = 0
        self.lives = self.config.data["lives"]

        self.game_over = False
        self.victory = False
        self.player_name = ""
        self.save_error = ""
        self.load_level(1)

        self.state = "playing"

    def load_level(self, level_number: int) -> None:
        """Load a level from the configuration."""

        levels = self.config.data["levels"]

        if level_number < 1 or level_number > len(levels):
            raise ValueError("Invalid level number.")

        level = levels[level_number - 1]

        if level_number == 1:
            seed = self.config.data["seed"]
        else:
            seed = secrets.randbelow(2**31 - 1) + 1

        maze = Maze(level["width"], level["height"], seed)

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

        self.create_ghosts()

        self.find_path = FindPath(self.maze)
        self.update_distances()

        self.renderer.build_maze_surface(self.maze)

    def create_ghosts(self) -> None:
        """Create four ghosts at the maze corners."""

        width = self.maze.width
        height = self.maze.height

        positions = [
            (0, 0),
            (width - 1, 0),
            (0, height - 1),
            (width - 1, height - 1)
        ]

        colors = [
            (160, 100, 255),
            (80, 255, 150),
            (255, 100, 160),
            (100, 200, 255)
        ]

        self.ghosts: list[Ghost] = []

        for position, color in zip(positions, colors):
            x, y = position

            if not self.maze.get_neighbors(x, y):
                raise ValueError(
                    f"Invalid ghost spawn position: {position}"
                )

            ghost = Ghost(self.maze, position, color)
            self.ghosts.append(ghost)

    def update_distances(self) -> None:
        """Calculate and share BFS distances with all ghosts."""

        position = (
            self.player.previous_x,
            self.player.previous_y
        )

        distances = self.find_path.get_distances(position)

        for ghost in self.ghosts:
            ghost.distances = distances

    def activate_power(self) -> None:
        """Activate frightened mode for all active ghosts."""

        for ghost in self.ghosts:
            ghost.frighten()

    def find_collision(self, ghost: Ghost) -> bool:
        """Check whether the player touches a ghost."""

        player_x, player_y = self.player.get_render_position()
        ghost_x, ghost_y = ghost.get_render_position()

        dx = player_x - ghost_x
        dy = player_y - ghost_y

        distance = math.hypot(dx, dy)

        return distance <= 0.6

    def process_collisions(self) -> bool:
        """Process collisions according to ghost states."""

        for ghost in self.ghosts:

            if ghost.state == "eaten":
                continue

            if not self.find_collision(ghost):
                continue

            if ghost.state == "frightened":
                ghost.eat()

                self.score += self.config.data[
                    "points_per_ghost"
                ]

            elif not self.invincible:
                self.lose_life()
                return True

        return False

    def lose_life(self) -> None:
        """Remove one life and reset the player."""

        self.lives -= 1

        if self.lives <= 0:
            self.game_over = True
            self.state = "game_over"
            return

        self.player.reset()

        for ghost in self.ghosts:
            ghost.reset()

        self.remaining_time = self.level_duration
        self.update_distances()

    def handle_events(self) -> None:
        """Handle keyboard input and window events."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
                return

            elif event.type == pygame.KEYDOWN:

                if self.state == "menu":
                    self.handle_menu(event.key)

                elif self.state == "playing":

                    if event.key == pygame.K_ESCAPE:
                        self.state = "paused"
                        self.selected_pause = 0

                    elif event.key in KEY_MAP:
                        self.player.request_direction(
                            KEY_MAP[event.key]
                        )

                    else:
                        self.handle_cheat(event.key)

                elif self.state == "paused":
                    self.handle_pause(event.key)

                elif self.state in ("highscores", "instructions"):

                    if event.key == pygame.K_ESCAPE:
                        self.state = "menu"

                elif self.state in ("game_over", "victory"):
                    self.handle_end_screen(event)

    def handle_end_screen(self, event: pygame.event.Event) -> None:
        """Edit the name and save the score."""
        self.save_error = ""
        if event.key == pygame.K_ESCAPE:
            self.state = "menu"
            self.selected_option = 0
        elif event.key == pygame.K_BACKSPACE:
            self.player_name = self.player_name[:-1]
        elif event.key == pygame.K_RETURN:
            if not self.player_name.strip():
                self.save_error = "ENTER A NAME"
            elif self.highscores.save(self.player_name, self.score):
                self.state = "menu"
                self.selected_option = 0
            else:
                self.save_error = self.highscores.error
        elif len(self.player_name) < self.max_name_length:
            character = event.unicode
            if character.isascii() and (
                character.isalnum() or character == " "
            ):
                self.player_name += character.upper()

    def handle_menu(self, key: int) -> None:
        """Handle keyboard navigation in the main menu."""

        if key == pygame.K_UP:
            self.selected_option = (
                self.selected_option - 1
            ) % len(self.menu_options)

        elif key == pygame.K_DOWN:
            self.selected_option = (
                self.selected_option + 1
            ) % len(self.menu_options)

        elif key == pygame.K_RETURN:
            self.select_option()

        elif key == pygame.K_ESCAPE:
            self.running = False

    def handle_pause(self, key: int) -> None:
        """Handle keyboard navigation in the pause menu."""

        if key == pygame.K_UP:
            self.selected_pause = (
                self.selected_pause - 1
            ) % len(self.pause_options)

        elif key == pygame.K_DOWN:
            self.selected_pause = (
                self.selected_pause + 1
            ) % len(self.pause_options)

        elif key == pygame.K_RETURN:
            self.select_pause_option()

        elif key == pygame.K_ESCAPE:
            self.state = "playing"

    def select_pause_option(self) -> None:
        """Execute the selected pause menu option."""

        option = self.pause_options[self.selected_pause]

        if option == "RESUME":
            self.state = "playing"

        elif option == "MAIN MENU":
            self.state = "menu"
            self.selected_option = 0

    def select_option(self) -> None:
        """Execute the selected main menu option."""

        option = self.menu_options[self.selected_option]

        if option == "START GAME":
            self.start_game()

        elif option == "HIGHSCORES":
            self.state = "highscores"

        elif option == "INSTRUCTIONS":
            self.state = "instructions"

        elif option == "EXIT":
            self.running = False

    def update(self, delta_time: float) -> None:
        """Update movement, scoring, collisions and levels."""

        if self.state != "playing":
            return

        if self.game_over or self.victory:
            return

        # Update countdown timer
        self.remaining_time = max(
            0.0, self.remaining_time - delta_time
        )

        # Handle timeout
        if self.remaining_time <= 0:
            if self.invincible:
                self.remaining_time = self.level_duration
            else:
                self.lose_life()
            return

        # Update player movement
        speed = 2 if self.fast else 1
        reached = self.player.update(delta_time * speed)

        # Recalculate distances when the player reaches a cell
        if reached:
            self.update_distances()

        # Update ghost movement
        if not self.frozen:
            for ghost in self.ghosts:
                ghost.update(delta_time)

        # Collect pellets
        for x, y in reached:
            pellet_type = self.pellets.collect(x, y)

            if pellet_type == "regular":
                self.score += self.config.data[
                    "points_per_pacgum"
                ]

            elif pellet_type == "power":
                self.score += self.config.data[
                    "points_per_super_pacgum"
                ]

                self.activate_power()

        # Process collisions
        if self.process_collisions():
            return

        # Check level completion
        if self.pellets.is_complete():
            self.advance_level()

    def render(self) -> None:
        """Render the current game state."""

        if self.state == "menu":
            self.renderer.draw_menu(
                self.menu_options,
                self.selected_option
            )

        elif self.state == "paused":
            self.renderer.draw_pause_menu(
                self.pause_options,
                self.selected_pause
            )

        elif self.state == "playing":
            self.renderer.display_maze()
            self.renderer.draw_pellets(self.pellets)
            self.renderer.draw_ghosts(self.ghosts)
            self.renderer.draw_player(self.player)

            self.renderer.draw_hud(
                self.score,
                self.lives,
                self.current_level,
                math.ceil(self.remaining_time)
            )

            active = []
            if self.invincible:
                active.append("F1 INVINCIBLE")
            if self.frozen:
                active.append("F3 FROZEN")
            if self.fast:
                active.append("F5 SPEED X2")
            if active:
                self.renderer.draw_centered_text(
                    "   ".join(active), 46, 2, (255, 180, 50)
                )

        elif self.state == "highscores":
            self.renderer.clear()
            draw = self.renderer.draw_centered_text
            white = self.renderer.text_color
            draw("HIGHSCORES", 55, 5, (255, 180, 50))
            if self.highscores.error:
                draw(self.highscores.error, 280, 3, white)
            elif not self.highscores.entries:
                draw("NO SCORES YET", 280, 3, white)
            for rank, (name, score) in enumerate(self.highscores.entries, 1):
                line = f"{rank:2}  {name:10}  {score:8}"
                scale = min(3, max(1, 860 // (6 * len(line))))
                draw(line, 115 + rank * 42, scale, white)
            draw("ESC TO RETURN", 615, 3, (255, 180, 50))

        elif self.state == "instructions":
            self.renderer.draw_instructions()

        elif self.state in ("game_over", "victory"):
            self.renderer.draw_end_screen(
                self.score, self.victory, self.player_name
            )

            if self.save_error:
                self.renderer.draw_centered_text(
                    self.save_error, 465, 2, (255, 100, 100)
                )

        self.renderer.update()

    def run(self) -> None:
        """Run the main game loop."""

        self.running = True
        previous_time = time.perf_counter()

        try:
            while self.running:
                current_time = time.perf_counter()
                delta_time = current_time - previous_time
                previous_time = current_time

                delta_time = min(delta_time, 0.25)

                self.handle_events()

                if not self.running:
                    break

                self.update(delta_time)
                self.render()

                # Limit frame rate to approximately 60 FPS
                frame_time = time.perf_counter() - current_time
                sleep_time = (1 / 60) - frame_time

                if sleep_time > 0:
                    time.sleep(sleep_time)

        finally:
            self.renderer.close()
