"""Test level selection and progression."""

import os
from unittest.mock import patch

from src.config import Config
from src.engine import Engine


def test_short_config() -> None:
    """Preserve custom levels and fill missing positions."""
    config = Config("config.json")
    first = {"width": 17, "height": 17}
    levels = config.validate_levels([first])
    assert len(levels) == 10
    assert levels[0] == first
    assert len(config.validate_levels([])) == 10


def test_level_seeds() -> None:
    """Repeat the first layout and use a fresh seed for later loads."""
    with patch.dict(os.environ, SDL_VIDEODRIVER="dummy"):
        engine = Engine(Config("config.json"))
        try:
            engine.start_game()
            first = engine.maze.grid
            with patch("src.engine.secrets.randbelow", side_effect=[7, 9]):
                engine.load_level(1)
                assert engine.maze.grid == first
                engine.load_level(2)
                assert engine.maze.seed == 8
                engine.load_level(2)
                assert engine.maze.seed == 10
        finally:
            engine.renderer.close()


def test_level_progression() -> None:
    """Simulate level completion and check victory and carried state."""
    with patch.dict(os.environ, SDL_VIDEODRIVER="dummy"):
        engine = Engine(Config("config.json"))
        try:
            engine.start_game()
            engine.score = 123
            engine.lives = 2
            count = len(engine.config.data["levels"])
            assert count >= 10
            for number in range(1, count + 1):
                assert engine.current_level == number
                assert engine.state == "playing"
                assert engine.remaining_time == engine.level_duration
                assert len(engine.pellets.power) == 4
                assert len(engine.ghosts) == 4
                engine.render()
                engine.remaining_time = 1.0
                engine.pellets.regular.clear()
                engine.update(0.0)
            assert engine.state == "victory"
            assert (engine.score, engine.lives) == (123, 2)
        finally:
            engine.renderer.close()
