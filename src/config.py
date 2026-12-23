from fileinput import filename
import json
import re
from typing import Any


class Config:
    """We will load and manage the configuration"""

    DEFAULTS: dict[str, Any] = {
        "highscore_filename": "highscore.json",
        "lives": 3,
        "pacgum": 42,
        "points_per_pacgum": 10,
        "points_per_super_pacgum": 50,
        "points_per_ghost": 200,
        "seeds": 42,
        "level_max_time": 90,
        "levels": [
            {"width": 15, "height": 15},
            {"width": 20, "height": 20},
            
        ]
    }

    INTEGER_MINIMUMS: dict[str, int] = {
    "lives": 1,
    "pacgum": 1,
    "points_per_pacgum": 0,
    "points_per_super_pacgum": 0,
    "points_per_ghost": 0,
    "seed": 1,
    "level_max_time": 1
}

    def __init__(self, filename: str) -> None:
        """initialize and process the configuration."""
        self.filename = filename
        raw_data = self.load_config()
        self.data = self.apply_defaults(raw_data)

    def apply_defaults(self, data: dict[str, Any]) -> dict[str, Any]:
        """applying default value for missing configuration"""
        result: dict[str, Any] = {}

        for key, default_value in self.DEFAULTS.items():
            if key not in data:
                print(f"Warning: Missing '{key}', using {default_value}")
                result[key] = default_value

            elif key in self.INTEGER_MINIMUMS:
                minimum = self.INTEGER_MINIMUMS[key]
                result[key] = self.validate_integer(
                    key, data[key], default_value, minimum
                )
            else:
                result[key] = data[key]
        return result

    def load_config(self) -> dict[str, Any]:
        """ now read the config from JSON file"""
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                content = ""
                for line in file:
                    if line.strip().startswith('#'):
                        continue
                    content += line

            data: dict[str, Any] = json.loads(content)

            return data
        
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            
        except PermissionError:
            print(f"Error: Permission denied while reading the file {self.filename}.")
            
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON format {self.filename}.")
            
        return {}

    def validate_integer(
        self, 
        key: str, 
        value: Any, 
        default: int, 
        minimum: int
        ) -> int:
        """Validate that the value is an integer."""
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or value < minimum
        ):
            print(f"Warning: Invalid value for '{key}', using {default}")
            return default

        return value




