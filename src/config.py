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



