"""Test scores in a temporary directory, away from game data."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from src.highscores import HighScores


class TestHighScores(TestCase):
    def setUp(self) -> None:
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "scores.json"
        self.board = HighScores(str(self.path))

    def test_missing_file(self) -> None:
        assert self.board.entries == []
        assert not self.board.error

    def test_restart(self) -> None:
        assert self.board.save("waqas 1", 0)
        assert HighScores(str(self.path)).entries == [("WAQAS 1", 0)]

    def test_top_ten(self) -> None:
        for i in range(12):
            assert self.board.save("A", i)
        board = HighScores(str(self.path))
        assert [s for _, s in board.entries] == list(range(11, 1, -1))

    def test_invalid_input(self) -> None:
        for name in ("", "   ", "A!", "ABCDEFGHIJK"):
            assert not self.board.save(name, 10)
        assert not self.board.save("A", -1)
        assert not self.board.save("A", True)
        assert not self.path.exists()

    def test_malformed_file(self) -> None:
        self.path.write_text("broken", encoding="utf-8")
        board = HighScores(str(self.path))
        assert not board.save("A", 10)
        assert self.path.read_text(encoding="utf-8") == "broken"

    def test_write_error(self) -> None:
        board = HighScores(str(self.path / "missing" / "scores.json"))
        assert not board.save("A", 10)
        assert board.entries == []
