from copy import deepcopy
import json
from typing import Any


class Config:
    """We will load and manage the configuration"""

    DEFAULTS: dict[str, Any] = {
        "highscore_filename": "highscore.json",
        "lives": 3,
        "points_per_pacgum": 10,
        "points_per_super_pacgum": 50,
        "points_per_ghost": 200,
        "seed": 42,
        "level_max_time": 90,
        "levels": [
            {"width": 15, "height": 15},
            {"width": 15, "height": 15},
            {"width": 16, "height": 16},
            {"width": 16, "height": 16},
            {"width": 17, "height": 17},
            {"width": 17, "height": 17},
            {"width": 18, "height": 18},
            {"width": 18, "height": 18},
            {"width": 19, "height": 19},
            {"width": 20, "height": 20},
        ]
    }

    INTEGER_MINIMUMS: dict[str, int] = {
        "lives": 1,
        "points_per_pacgum": 0,
        "points_per_super_pacgum": 0,
        "points_per_ghost": 0,
        "seed": 1,
        "level_max_time": 1
    }

    def validate_string(
        self,
        key: str,
        value: Any,
        default: str
    ) -> str:
        """Validate nonempty string configuration values."""
        if (
            not isinstance(value, str)
            or not value.strip()
            or "\x00" in value
        ):
            print(f"Warning: Invalid value for '{key}', using {default}")
            return default
        return value.strip()

    def validate_levels(
        self,
        levels: Any
    ) -> list[dict[str, int]]:
        """Validate level configurations."""

        if not isinstance(levels, list) or not levels:
            print("Warning: Invalid levels, using defaults.")
            return [level.copy() for level in self.DEFAULTS["levels"]]

        validated_levels: list[dict[str, int]] = []

        for number, level in enumerate(levels, start=1):
            if not isinstance(level, dict):
                print(f"Warning: Invalid level {number}, skipping.")
                continue
            # Keep at least ten pixels per cell on the 900 x 700 display.
            width = self.validate_integer(
                f"Level {number} width",
                level.get("width"), 15, 15, 86
            )

            height = self.validate_integer(
                f"Level {number} height",
                level.get("height"), 15, 15, 61
            )

            validated_levels.append({
                "width": width,
                "height": height
            })

        if not validated_levels:
            print("Warning: No valid levels found, using defaults.")
            return [level.copy() for level in self.DEFAULTS["levels"]]

        if len(validated_levels) < 10:
            print("Warning: Filling missing levels up to level 10.")
            for default in self.DEFAULTS["levels"][len(validated_levels):]:
                validated_levels.append(default.copy())

        return validated_levels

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
                result[key] = deepcopy(default_value)

            elif key in self.INTEGER_MINIMUMS:
                minimum = self.INTEGER_MINIMUMS[key]
                result[key] = self.validate_integer(
                    key, data[key], default_value, minimum
                )

            elif key == "highscore_filename":
                result[key] = self.validate_string(
                    key, data[key], default_value
                )

            elif key == "levels":
                result[key] = self.validate_levels(data[key])

            else:
                result[key] = data[key]

        return result

    def load_config(self) -> dict[str, Any]:
        """Read and validate the JSON configuration file."""
        try:
            with open(self.filename, "r", encoding="utf-8-sig") as file:
                content = ""

                for line in file:
                    if line.strip().startswith("#"):
                        continue
                    content += line

            data: Any = json.loads(content)

            if not isinstance(data, dict):
                print("Warning: Configuration must be a JSON object.")
                return {}

            return data

        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")

        except PermissionError:
            print(f"Error: Permission denied for '{self.filename}'.")

        except json.JSONDecodeError:
            print(f"Error: Invalid JSON format in '{self.filename}'.")

        except UnicodeDecodeError:
            print("Error: Configuration file must use UTF-8 encoding.")

        except (ValueError, RecursionError):
            print("Error: Configuration contains invalid or nested data.")

        except OSError as error:
            print(f"Error: Cannot read configuration file: {error}")

        return {}

    def validate_integer(
        self,
        key: str,
        value: Any,
        default: int,
        minimum: int,
        maximum: int = 2**31 - 1
    ) -> int:
        """Validate that the value is an integer."""
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or value < minimum
            or value > maximum
        ):
            print(f"Warning: Invalid value for '{key}', using {default}")
            return default

        return value
