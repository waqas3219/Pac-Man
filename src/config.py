import json
from typing import Any


class Config:
    """We will load and manage the configuration"""

    def __init__(self, filename: str) -> None:
        """Load the configuration from a JSON file."""
        self.filename = filename
        self.data = self.load_config()

    def load_config(self) -> dict[str, Any]:
        """ now read the config from JSON file"""
        with open(self.filename, "r", encoding="utf-8") as file:
            data: dict[str, Any] = json.load(file)
        return data
