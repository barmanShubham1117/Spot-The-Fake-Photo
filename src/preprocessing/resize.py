from __future__ import annotations

import cv2
import numpy as np


def resize_image(image: np.ndarray, target_size: tuple[int, int] | None = None) -> np.ndarray:
    """Resize the image while preserving aspect ratio by default."""
    if target_size is None:
        target_size = (256, 256)
    height, width = image.shape[:2]
    if height == 0 or width == 0:
        raise ValueError("Image dimensions must be non-zero")

    target_height, target_width = target_size
    scale = min(target_width / width, target_height / height)
    new_width = max(1, int(round(width * scale)))
    new_height = max(1, int(round(height * scale)))
    resized = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)
    return cv2.copyMakeBorder(
        resized,
        0,
        target_height - new_height,
        0,
        target_width - new_width,
        cv2.BORDER_CONSTANT,
        value=0,
    )
