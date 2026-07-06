from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

from src.preprocessing.exceptions import MissingFileError


SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp"}


def load_image(path: Path | str) -> np.ndarray:
    """Load an image from disk into a NumPy array."""
    image_path = Path(path)
    if not image_path.exists():
        raise MissingFileError(f"Image file not found: {image_path}")
    if image_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise MissingFileError(f"Unsupported image format: {image_path.suffix}")

    image = cv2.imread(str(image_path), cv2.IMREAD_UNCHANGED)
    if image is None:
        raise MissingFileError(f"Could not read image file: {image_path}")
    return image
