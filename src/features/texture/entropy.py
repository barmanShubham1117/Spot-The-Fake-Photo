from __future__ import annotations

import numpy as np


def compute_entropy(gray: np.ndarray) -> float:
    """Return the Shannon entropy of a grayscale image histogram."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    hist, _ = np.histogram(image, bins=256, range=(0, 255))
    hist = hist.astype(np.float32)
    hist = hist[hist > 0]
    probabilities = hist / hist.sum()
    return float(-np.sum(probabilities * np.log2(probabilities + 1e-12)))
