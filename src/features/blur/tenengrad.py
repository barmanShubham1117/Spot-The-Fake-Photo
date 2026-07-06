from __future__ import annotations

import numpy as np

from src.features.edge.gradients import compute_gradients


def compute_tenengrad_from_magnitude(
    magnitude: np.ndarray,
    threshold: float = 10.0,
) -> float:
    """Return Tenengrad sharpness from a precomputed gradient magnitude map."""
    strong = magnitude[magnitude > threshold]
    if strong.size == 0:
        return 0.0
    return float(np.mean(np.square(strong)))


def compute_tenengrad(gray: np.ndarray, threshold: float = 10.0) -> float:
    """Return mean squared Sobel magnitude above a focus threshold."""
    magnitude = compute_gradients(gray)["magnitude"]
    return compute_tenengrad_from_magnitude(magnitude, threshold)
