import pygame

from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.player import Player
from src.pellets import Pellets
from src.bitmap import FONT
from src.ghost import Ghost


class Renderer:
    """Manage the graphical display."""

    def __init__(self, width: int, height: int) -> None:
        """Initialize the graphical window."""
        self.width = width
        self.height = height
        self.cell_size = 30

        self.wall_color = (50, 150, 255)
        self.pellet_color = (255, 255, 255)
        self.power_color = (255, 180, 100)
        self.background_color = (0, 0, 50)
        self.player_color = (255, 160, 30)

        self.margin = 20
        self.hud_height = 50
        self.text_color = (255, 255, 255)
        self.offset_x = 0
        self.offset_y = 0

        pygame.display.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )
        self.maze_surface = pygame.Surface(
            (self.width, self.height)
        )

        pygame.display.set_caption("Maze Game")

    def clear(self) -> None:
        """clear screen with background color"""
        self.screen.fill(self.background_color)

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
            self.maze_surface.set_at((x, y), color)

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

    def draw_circle(
        self,
        center_x: int,
        center_y: int,
        radius: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw a filled circle using individual pixels."""

        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):

                if dx * dx + dy * dy <= radius * radius:
                    x = center_x + dx
                    y = center_y + dy

                    if 0 <= x < self.width and 0 <= y < self.height:
                        self.screen.set_at((x, y), color)

    def draw_cell(self, maze: Maze, x: int, y: int) -> None:
        """Draw the walls of a single maze cell."""
        px, py = self.grid_to_pixel(x, y)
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

    def draw_maze(self, maze: Maze) -> None:
        """Draw every cell in the maze."""

        for y in range(maze.height):
            for x in range(maze.width):
                self.draw_cell(maze, x, y)

    def calculate_layout(self, maze: Maze) -> None:
        """Calculate cell size and center the maze below the HUD."""

        available_width = self.width - (2 * self.margin)

        available_height = (
            self.height - (2 * self.margin) - self.hud_height
        )

        cell_width = available_width // maze.width
        cell_height = available_height // maze.height

        self.cell_size = min(cell_width, cell_height)

        maze_width = maze.width * self.cell_size
        maze_height = maze.height * self.cell_size

        self.offset_x = (
            self.margin + (available_width - maze_width) // 2
        )

        self.offset_y = (
            self.hud_height
            + self.margin
            + (available_height - maze_height) // 2
        )

    def grid_to_pixel(self, x: int, y: int) -> tuple[int, int]:
        """Convert grid coordinates to pixel coordinates."""

        px = self.offset_x + x * self.cell_size
        py = self.offset_y + y * self.cell_size

        return px, py

    def cell_center(self, x: int, y: int) -> tuple[int, int]:
        """Return the center pixel coordinates of a cell."""

        px, py = self.grid_to_pixel(x, y)

        center_x = px + self.cell_size // 2
        center_y = py + self.cell_size // 2

        return center_x, center_y

    def build_maze_surface(self, maze: Maze) -> None:
        """Prepare the static maze background."""
        self.calculate_layout(maze)
        self.maze_surface.fill(self.background_color)
        self.draw_maze(maze)

    def display_maze(self) -> None:
        """Display the cached maze background."""
        self.screen.blit(self.maze_surface, (0, 0))

    def draw_player(self, player: Player) -> None:
        """Draw the player using interpolated coordinates."""

        render_x, render_y = player.get_render_position()

        center_x = round(
            self.offset_x + render_x * self.cell_size + self.cell_size // 2
        )

        center_y = round(
            self.offset_y + render_y * self.cell_size + self.cell_size // 2
        )

        radius = self.cell_size // 3

        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                if abs(dx) + abs(dy) <= radius:
                    self.screen.set_at(
                        (center_x + dx, center_y + dy),
                        self.player_color
                    )

    def draw_ghost(self, ghost: Ghost) -> None:
        """Draw a ghost according to its current state."""

        if ghost.state == "eaten":
            return

        render_x, render_y = ghost.get_render_position()

        center_x = round(
            self.offset_x + render_x * self.cell_size
            + self.cell_size // 2
        )

        center_y = round(
            self.offset_y + render_y * self.cell_size
            + self.cell_size // 2
        )

        radius = self.cell_size // 3

        if ghost.state == "frightened":
            color = ghost.frightened_color
        else:
            color = ghost.color

        self.draw_circle(
            center_x,
            center_y,
            radius,
            color
        )

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        """Draw all ghosts inside the maze."""

        for ghost in ghosts:
            self.draw_ghost(ghost)

    def draw_pellets(self, pellets: Pellets) -> None:
        """Draw regular and power pellets."""

        regular_radius = max(1, self.cell_size // 12)
        power_radius = max(2, self.cell_size // 5)

        for x, y in pellets.regular:
            center_x, center_y = self.cell_center(x, y)

            self.draw_circle(
                center_x,
                center_y,
                regular_radius,
                self.pellet_color
            )

        for x, y in pellets.power:
            center_x, center_y = self.cell_center(x, y)

            self.draw_circle(
                center_x,
                center_y,
                power_radius,
                self.power_color
            )

    def draw_character(
        self,
        character: str,
        x: int,
        y: int,
        scale: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw a bitmap character using individual pixels."""

        if character not in FONT:
            return

        pattern = FONT[character]

        for row, line in enumerate(pattern):
            for column, pixel in enumerate(line):

                if pixel == "1":
                    start_x = x + column * scale
                    start_y = y + row * scale

                    for dy in range(scale):
                        for dx in range(scale):
                            px = start_x + dx
                            py = start_y + dy

                            if 0 <= px < self.width:
                                if 0 <= py < self.height:
                                    self.screen.set_at(
                                        (px, py), color
                                    )

    def draw_text(
        self,
        text: str,
        x: int,
        y: int,
        scale: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw a string using bitmap characters."""

        current_x = x

        for character in text:
            self.draw_character(
                character,
                current_x,
                y,
                scale,
                color
            )

            current_x += 6 * scale

    def draw_centered_text(
        self,
        text: str,
        y: int,
        scale: int,
        color: tuple[int, int, int]
    ) -> None:
        """Draw horizontally centered bitmap text."""

        text_width = (len(text) * 6 - 1) * scale

        x = (self.width - text_width) // 2

        self.draw_text(
            text,
            x,
            y,
            scale,
            color
        )

    def draw_menu(
        self,
        options: list[str],
        selected: int
    ) -> None:
        """Draw the main menu."""

        self.clear()

        self.draw_centered_text(
            "MAZE GAME",
            120,
            6,
            (255, 180, 50)
        )

        for index, option in enumerate(options):

            if index == selected:
                color = (255, 180, 50)
                text = "> " + option
            else:
                color = (255, 255, 255)
                text = option

            self.draw_centered_text(
                text,
                280 + index * 60,
                3,
                color
            )

    def draw_pause_menu(
        self,
        options: list[str],
        selected: int
    ) -> None:
        """Draw the pause menu."""

        self.clear()

        self.draw_centered_text(
            "PAUSED",
            180,
            6,
            (255, 180, 50)
        )

        for index, option in enumerate(options):

            if index == selected:
                color = (255, 180, 50)
                text = "> " + option
            else:
                color = (255, 255, 255)
                text = option

            self.draw_centered_text(
                text,
                320 + index * 60,
                3,
                color
            )

    def draw_instructions(self) -> None:
        """Display game controls and instructions."""

        self.clear()

        title_color = (255, 180, 50)
        heading_color = (100, 200, 255)

        self.draw_centered_text(
            "INSTRUCTIONS",
            50,
            5,
            title_color
        )

        self.draw_centered_text(
            "CONTROLS",
            140,
            3,
            heading_color
        )

        controls = [
            "ARROW KEYS TO MOVE",
            "ESC TO PAUSE",
            "ENTER TO SELECT"
        ]

        for index, text in enumerate(controls):
            self.draw_centered_text(
                text,
                185 + index * 35,
                3,
                self.text_color
            )

        self.draw_centered_text(
            "RULES",
            310,
            3,
            heading_color
        )

        rules = [
            "COLLECT ALL REGULAR PELLETS",
            "AVOID NORMAL GHOSTS",
            "EAT POWER PELLETS",
            "EAT FRIGHTENED GHOSTS",
            "FINISH BEFORE TIME RUNS OUT"
        ]

        for index, text in enumerate(rules):
            self.draw_centered_text(
                text,
                355 + index * 35,
                3,
                self.text_color
            )

        self.draw_centered_text(
            "F1 INVINCIBLE   F2 SKIP LEVEL   F3 FREEZE GHOSTS",
            545, 2, heading_color
        )
        self.draw_centered_text(
            "F4 EXTRA LIFE   F5 DOUBLE SPEED",
            573, 2, heading_color
        )
        self.draw_centered_text(
            "ESC TO RETURN",
            630,
            3,
            title_color
        )

    def draw_hud(
        self,
        score: int,
        lives: int,
        level: int,
        remaining_time: int
    ) -> None:
        """Display score, lives, level and remaining time."""

        scale = 3
        y = 15

        self.draw_text(
            f"SCORE: {score}",
            20,
            y,
            scale,
            self.text_color
        )

        self.draw_text(
            f"LIVES: {lives}",
            self.width // 4,
            y,
            scale,
            self.text_color
        )

        self.draw_text(
            f"LEVEL: {level}",
            self.width // 2,
            y,
            scale,
            self.text_color
        )

        self.draw_text(
            f"TIME: {remaining_time}",
            3 * self.width // 4,
            y,
            scale,
            self.text_color
        )

    def draw_end_screen(
        self, score: int, victory: bool, player_name: str
    ) -> None:
        """Show the final score and invite the player to enter a name."""
        self.clear()
        draw = self.draw_centered_text
        title = "VICTORY" if victory else "GAME OVER"
        color = (80, 255, 150) if victory else (255, 90, 90)
        draw(title, 100, 6, color)
        if victory:
            draw("CONGRATULATIONS", 180, 3, self.text_color)
        draw(f"FINAL SCORE: {score}", 260, 4, (255, 180, 50))
        draw("ENTER YOUR NAME", 350, 3, self.text_color)
        draw(player_name, 410, 4, (100, 200, 255))
        draw("PRESS ENTER TO SAVE", 530, 3, self.text_color)
        draw("ESC TO RETURN", 600, 3, (255, 180, 50))
