from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Sequence

from src.utils.config import load_config
from src.utils.logging_utils import get_logger


LOGGER = get_logger("predict")


def main(args: Sequence[str] | None = None) -> int:
    """CLI entry point for the project."""
    args = list(args or sys.argv[1:])
    config = load_config()
    input_path = args[0] if args else ""

    payload = {
        "status": "ok",
        "prediction": "placeholder",
        "input_path": input_path,
        "project_name": config["project_name"],
    }
    print(json.dumps(payload))
    LOGGER.info("Prediction placeholder completed for %s", input_path or "<none>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
