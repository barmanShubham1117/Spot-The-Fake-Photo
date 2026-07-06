from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


CONFIG_DIR = Path(__file__).resolve().parents[1] / ".." / "configs"
DEFAULT_CONFIG_PATH = CONFIG_DIR / "default.yaml"
APP_CONFIG_PATH = CONFIG_DIR / "app.yaml"


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Load the YAML configuration for the project."""
    config_path = Path(path) if path is not None else APP_CONFIG_PATH
    if not config_path.exists():
        config_path = DEFAULT_CONFIG_PATH

    with config_path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle) or {}

    with DEFAULT_CONFIG_PATH.open("r", encoding="utf-8") as handle:
        default_config = yaml.safe_load(handle) or {}

    merged = dict(default_config)
    merged.update(config)
    if "target_size" in config:
        merged["target_size"] = config["target_size"]
    return merged
