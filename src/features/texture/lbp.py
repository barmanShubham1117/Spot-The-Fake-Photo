from __future__ import annotations

import numpy as np


def compute_lbp(gray: np.ndarray) -> np.ndarray:
    """Return a simple LBP-style descriptor image for a grayscale array."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    result = np.zeros_like(image, dtype=np.uint8)
    for row in range(1, image.shape[0] - 1):
        for col in range(1, image.shape[1] - 1):
            center = image[row, col]
            values = [
                image[row - 1, col - 1],
                image[row - 1, col],
                image[row - 1, col + 1],
                image[row, col + 1],
                image[row + 1, col + 1],
                image[row + 1, col],
                image[row + 1, col - 1],
                image[row, col - 1],
            ]
            bits = int(sum(1 if value >= center else 0 for value in values))
            result[row, col] = bits % 256
    return result
