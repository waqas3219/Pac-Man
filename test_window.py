import pygame

from src import renderer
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
        renderer.clear()
        white = (255, 255, 255)

        renderer.draw_line(100, 100, 400, 100, white)
        renderer.draw_line(400, 100, 400, 400, white)
        renderer.draw_line(400, 400, 100, 400, white)
        renderer.draw_line(100, 400, 100, 100, white)

        renderer.update()
        renderer.update()

    renderer.close()


if __name__ == "__main__":
    main()