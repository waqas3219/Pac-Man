import pygame


class Renderer:
    """Manage the graphical display."""

    def __init__(self, width: int, height: int) -> None:
        """Initialize the graphical window."""
        self.width = width
        self.height = height

        pygame.display.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("Maze Game")

    def clear(self) -> None:
        """clear screen with background color"""
        self.screen.fill((0, 0, 50))

    def update(self) -> None:
        """Update the display."""
        pygame.display.flip()

    def close(self) -> None:
        """Close the graphical window."""
        pygame.display.quit()