"""Check configuration loading without changing the user configuration."""

from pathlib import Path

from src.config import Config


def test_comments_and_unknown_keys(tmp_path: Path) -> None:
    """Load a Windows UTF-8 file with comments and extra keys."""
    path = tmp_path / "settings.json"
    path.write_text(
        '  # settings\n{"lives": 5, "extra": 0}', encoding="utf-8-sig"
    )
    data = Config(str(path)).data
    assert data["lives"] == 5
    assert "extra" not in data


def test_invalid_numbers(tmp_path: Path) -> None:
    """Reject booleans, negative points and unreasonable timers."""
    path = tmp_path / "settings.json"
    path.write_text(
        '{"lives": true, "points_per_ghost": -5, "level_max_time": 1' +
        '0' * 400 + '}'
    )
    data = Config(str(path)).data
    assert data["lives"] == 3
    assert data["points_per_ghost"] == 200
    assert data["level_max_time"] == 90


def test_size_limits(tmp_path: Path) -> None:
    """Preserve valid dimensions when the other dimension is invalid."""
    path = tmp_path / "settings.json"
    path.write_text('{"levels": [{"width": 999999, "height": 17}]}')
    levels = Config(str(path)).data["levels"]
    assert levels[0] == {"width": 15, "height": 17}
    assert len(levels) == 10


def test_invalid_file(tmp_path: Path) -> None:
    """Recover from malformed JSON using independent defaults."""
    path = tmp_path / "settings.json"
    path.write_text("{bad")
    config = Config(str(path))
    assert config.data == Config.DEFAULTS
    assert config.data["levels"] is not Config.DEFAULTS["levels"]


def test_invalid_score_filename(tmp_path: Path) -> None:
    """Reject embedded null characters."""
    path = tmp_path / "settings.json"
    path.write_text('{"highscore_filename":"x\\u0000y"}')
    assert Config(str(path)).data["highscore_filename"] == "highscore.json"
