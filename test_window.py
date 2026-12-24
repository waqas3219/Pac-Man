import pygame


def main() -> None:
    """Create the application window."""
    pygame.display.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Maze Game")

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))
        pygame.display.flip()

    pygame.display.quit()


if __name__ == "__main__":
    main()