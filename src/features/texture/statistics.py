from __future__ import annotations

import numpy as np


def compute_local_variance(gray: np.ndarray) -> float:
    """Return the mean local variance of a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    window = np.ones((3, 3), dtype=np.float32) / 9.0
    blurred = np.pad(image, 1, mode="edge")
    local_mean = np.zeros_like(image)
    for row in range(3):
        for col in range(3):
            local_mean += blurred[row : row + image.shape[0], col : col + image.shape[1]] * window[row, col]
    variance = np.mean((image - local_mean) ** 2)
    return float(variance)


def compute_texture_uniformity(gray: np.ndarray) -> float:
    """Return a simple measure of texture concentration."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    hist, _ = np.histogram(image, bins=256, range=(0, 255))
    hist = hist.astype(np.float32)
    hist = hist[hist > 0]
    probabilities = hist / hist.sum()
    return float(np.sum(probabilities**2))
