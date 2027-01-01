"""Save ten best scores in a JSON file."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile


class HighScores:
    """Load once at startup and save after each game."""

    def __init__(self, filename: str) -> None:
        """Load the leaderboard from the configured score file."""
        self.path = Path(filename)
        self.entries: list[tuple[str, int]] = []
        self.error = ""
        self.load()

    @staticmethod
    def valid(name: str, score: int) -> bool:
        """Accept names supported by the bitmap font and whole scores."""
        return (
            isinstance(name, str)
            and 1 <= len(name) <= 10
            and bool(name.strip())
            and name.isascii()
            and all(c.isalnum() or c == " " for c in name)
            and type(score) is int
            and score >= 0
        )

    def load(self) -> None:
        """Treat a missing file as a new board. Protect malformed files."""
        self.error = ""
        try:
            rows = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(rows, list):
                raise ValueError("Expected a list")
            entries = []
            for row in rows:
                if not isinstance(row, dict):
                    raise ValueError("Invalid entry")
                name, score = row["name"], row["score"]
                if not self.valid(name, score):
                    raise ValueError("Invalid name or score")
                entries.append((name.strip().upper(), score))
            entries.sort(key=lambda item: item[1], reverse=True)
            self.entries = entries[:10]
        except FileNotFoundError:
            self.entries = []
        except (ValueError, KeyError, OSError, RecursionError) as error:
            self.error = "CANNOT READ SCORES"
            print(f"{self.path}: {error}")

    def save(self, name: str, score: int) -> bool:
        """Replace the file only after writing the new list successfully."""
        if self.error:
            self.load()
            if self.error:
                return False
        if not self.valid(name, score):
            self.error = "INVALID NAME OR SCORE"
            return False

        entries = self.entries + [(name.strip().upper(), score)]
        entries.sort(key=lambda item: item[1], reverse=True)
        rows = [{"name": n, "score": s} for n, s in entries[:10]]

        temp = None
        try:
            with NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.path.parent,
                delete=False
            ) as file:
                temp = Path(file.name)
                json.dump(rows, file, indent=2)
            temp.replace(self.path)
        except (OSError, ValueError) as error:
            self.error = "CANNOT SAVE SCORE"
            print(f"{self.path}: {error}")
            if temp is not None:
                try:
                    temp.unlink(missing_ok=True)
                except OSError:
                    pass
            return False

        self.entries = entries[:10]
        return True
