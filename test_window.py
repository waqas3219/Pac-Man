import pygame

from src.renderer import Renderer


def main() -> None:
    """Test the Renderer class."""
    renderer = Renderer(900, 700)

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        renderer.clear()
        renderer.update()

    renderer.close()


if __name__ == "__main__":
    main()