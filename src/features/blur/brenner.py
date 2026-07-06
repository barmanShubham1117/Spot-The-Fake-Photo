from __future__ import annotations

import numpy as np

from src.features.edge.gradients import validate_grayscale


def compute_brenner_gradient(gray: np.ndarray) -> float:
    """Return the Brenner focus measure using two-pixel horizontal differences."""
    image = validate_grayscale(gray)
    if image.shape[1] < 3:
        return 0.0
    difference = image[:, 2:] - image[:, :-2]
    return float(np.mean(np.square(difference)))
