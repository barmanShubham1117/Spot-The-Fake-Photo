from __future__ import annotations

import numpy as np


def compute_multiscale_score(gray: np.ndarray) -> float:
    """Return a simple multi-scale moiré score from two image scales."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    coarse = np.mean(image[::2, ::2]) / (np.max(image) + 1e-6)
    fine = np.mean(image) / (np.max(image) + 1e-6)
    return float(np.clip((coarse + fine) / 2.0, 0.0, 1.0))
