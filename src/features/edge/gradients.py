from __future__ import annotations

import cv2
import numpy as np


def validate_grayscale(gray: np.ndarray) -> np.ndarray:
    """Return a safe grayscale float image for spatial analysis."""
    image = np.asarray(gray)
    if image.ndim != 2:
        raise ValueError("Spatial feature extraction requires a 2D grayscale image.")
    if image.size == 0:
        raise ValueError("Spatial feature extraction requires a non-empty image.")
    if not np.issubdtype(image.dtype, np.number):
        raise TypeError("Spatial feature extraction requires numeric image data.")
    return image.astype(np.float32, copy=False)


def compute_gradients(
    gray: np.ndarray,
    use_scharr: bool = False,
) -> dict[str, np.ndarray]:
    """Compute horizontal, vertical, magnitude, and orientation gradients."""
    image = validate_grayscale(gray)
    if use_scharr:
        gradient_x = cv2.Scharr(image, cv2.CV_32F, 1, 0)
        gradient_y = cv2.Scharr(image, cv2.CV_32F, 0, 1)
    else:
        gradient_x = cv2.Sobel(image, cv2.CV_32F, 1, 0, ksize=3)
        gradient_y = cv2.Sobel(image, cv2.CV_32F, 0, 1, ksize=3)

    magnitude = cv2.magnitude(gradient_x, gradient_y)
    orientation = np.mod(np.degrees(np.arctan2(gradient_y, gradient_x)), 180.0)
    return {
        "gradient_x": gradient_x,
        "gradient_y": gradient_y,
        "magnitude": magnitude.astype(np.float32, copy=False),
        "orientation": orientation.astype(np.float32, copy=False),
    }
