import os
from pathlib import Path

import yaml
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(env_prefix="CDINJ_")

    chroma_host: str = "localhost"
    chroma_port: int = 8000
    chroma_collection_name: str = "cdinj_code"

    config_dir: Path = Path(os.getenv("XDG_CONFIG_HOME", str(Path.home() / ".config"))) / "cdinj"

    def __init__(self, **values):
        super().__init__(**values)
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self._load_from_yaml()

    def _load_from_yaml(self):
        config_file = self.config_dir / "config.yaml"
        if config_file.exists():
            with open(config_file) as f:
                data = yaml.safe_load(f)
                if data:
                    for key, value in data.items():
                        if hasattr(self, key):
                            setattr(self, key, value)

    def save_to_yaml(self):
        """Save current settings to YAML file."""
        config_file = self.config_dir / "config.yaml"
        with open(config_file, "w") as f:
            yaml.dump(self.model_dump(exclude={"config_dir"}), f)


settings = Settings()
