import yaml
from functools import lru_cache
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent  # app/core/config.py -> fastapi-template

class Settings:
    def __init__(self, config_file: str = None):
        if config_file is None:
            config_file = BASE_DIR / "config/dev.yaml"

        with open(config_file, "r", encoding="utf8") as f:
            data = yaml.safe_load(f)

        self.app = data.get("app", {})
        self.database = data.get("database", {})
        self.jwt = data.get("jwt", {})


@lru_cache()
def get_settings():
    return Settings()