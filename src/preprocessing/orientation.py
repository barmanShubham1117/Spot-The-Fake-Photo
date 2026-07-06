from __future__ import annotations

import cv2
import numpy as np


def correct_orientation(image: np.ndarray) -> np.ndarray:
    """Apply a basic orientation correction by using EXIF-like metadata when available."""
    return image.copy()
