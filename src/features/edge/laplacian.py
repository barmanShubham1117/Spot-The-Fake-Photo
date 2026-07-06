from __future__ import annotations

import cv2
import numpy as np

from src.features.edge.gradients import validate_grayscale


def compute_laplacian_response(gray: np.ndarray) -> np.ndarray:
    """Return the Laplacian response used as a spatial sharpness cue."""
    image = validate_grayscale(gray)
    return cv2.Laplacian(image, cv2.CV_32F, ksize=3)


def compute_laplacian_sharpness(gray: np.ndarray) -> float:
    """Return variance of the Laplacian response."""
    response = compute_laplacian_response(gray)
    return float(np.var(response))
