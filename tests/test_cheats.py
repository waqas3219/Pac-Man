"""Test evaluation shortcuts through Pygame events."""

from unittest import TestCase
from unittest.mock import patch

import pygame

from src.config import Config
from src.engine import Engine


class TestCheats(TestCase):
    """Check gameplay keys, menu isolation and fresh games."""

    def setUp(self) -> None:
        """Start a game without a visible window."""
        env = patch.dict("os.environ", SDL_VIDEODRIVER="dummy")
        env.start()
        self.addCleanup(env.stop)
        self.game = Engine(Config("config.json"))
        self.addCleanup(self.game.renderer.close)
        self.game.start_game()

    def press(self, key: int) -> None:
        """Send a key through the regular event handler."""
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=key))
        self.game.handle_events()

    def test_invincible(self) -> None:
        """Prevent damage from both contact and timeouts."""
        lives = self.game.lives
        self.press(pygame.K_F1)
        with patch.object(self.game, "find_collision", return_value=True):
            assert not self.game.process_collisions()
        self.game.remaining_time = 0
        self.game.update(0.1)
        assert self.game.remaining_time == self.game.level_duration
        assert self.game.lives == lives
        self.press(pygame.K_F1)
        assert not self.game.invincible

    def test_skip(self) -> None:
        """Skip normally and finish the final level."""
        self.game.score = 90
        self.press(pygame.K_F2)
        assert self.game.current_level == 2
        assert self.game.score == 90
        self.game.load_level(len(self.game.config.data["levels"]))
        self.press(pygame.K_F2)
        assert self.game.state == "victory"

    def test_freeze(self) -> None:
        """Freeze movement and ghost timers together."""
        ghost = self.game.ghosts[0]
        ghost.frighten()
        self.press(pygame.K_F3)
        self.game.update(0.1)
        assert ghost.frightened_timer == ghost.frightened_duration
        assert ghost.direction is None
        self.press(pygame.K_F3)
        self.game.update(0.1)
        assert ghost.direction is not None

    def test_extra_life(self) -> None:
        """Ignore gameplay shortcuts while paused."""
        lives = self.game.lives
        self.press(pygame.K_F4)
        self.press(pygame.K_ESCAPE)
        self.press(pygame.K_F4)
        assert self.game.lives == lives + 1

    def test_speed(self) -> None:
        """Double only player time."""
        self.press(pygame.K_F5)
        with patch.object(self.game.player, "update", return_value=[]) as move:
            self.game.update(0.05)
            move.assert_called_once_with(0.1)
        assert self.game.remaining_time == self.game.level_duration - 0.05

    def test_restart(self) -> None:
        """Clear toggles and extra lives on a fresh game."""
        for key in (pygame.K_F1, pygame.K_F3, pygame.K_F4, pygame.K_F5):
            self.press(key)
        self.game.render()
        self.game.renderer.draw_instructions()
        self.game.start_game()
        assert not (self.game.invincible or self.game.fast or self.game.frozen)
        assert self.game.lives == self.game.config.data["lives"]
