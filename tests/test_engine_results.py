"""Regression tests for the end screens using a temporary score file."""

import os
from pathlib import Path
from unittest import TestCase
from tempfile import TemporaryDirectory

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame  # noqa: E402

from src.config import Config  # noqa: E402
from src.engine import Engine  # noqa: E402


class TestEngineResults(TestCase):
    """Check that the application stays open for score entry."""

    def setUp(self) -> None:
        """Use the project's configuration and isolate score writes."""
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.config = Config("config.json")
        path = Path(folder.name) / "scores.json"
        self.config.data["highscore_filename"] = str(path)
        self.engine = Engine(self.config)
        self.addCleanup(self.engine.renderer.close)
        self.engine.running = True
        self.engine.start_game()

    def test_loss(self) -> None:
        """The last life should open the game-over screen."""
        self.engine.lives = 1
        self.engine.lose_life()
        self.assertEqual(self.engine.state, "game_over")
        self.assertTrue(self.engine.running)
        self.engine.render()

    def test_victory(self) -> None:
        """Clearing the final level should open the victory screen."""
        self.engine.load_level(len(self.config.data["levels"]))
        self.engine.pellets.regular.clear()
        self.engine.pellets.power.clear()
        self.engine.update(0.0)
        self.assertEqual(self.engine.state, "victory")
        self.assertTrue(self.engine.running)
        self.engine.render()

    def test_save_and_reopen(self) -> None:
        """Submit a name with a space and check the next session."""
        self.engine.score = 123
        self.engine.lives = 1
        self.engine.lose_life()
        for char in "ab 1\r":
            pygame.event.post(pygame.event.Event(
                pygame.KEYDOWN, key=ord(char), unicode=char
            ))
        self.engine.handle_events()
        self.assertEqual(self.engine.state, "menu")
        self.engine.renderer.close()
        other = Engine(self.config)
        self.addCleanup(other.renderer.close)
        self.assertIn(("AB 1", 123), other.highscores.entries)
