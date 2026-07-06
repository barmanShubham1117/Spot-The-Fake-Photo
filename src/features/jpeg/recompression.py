from __future__ import annotations

import numpy as np


def compute_recompression_score(gray: np.ndarray) -> float:
    """Return a simple recompression-consistency score from histogram irregularity."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    hist, _ = np.histogram(image, bins=64, range=(0, 255))
    hist = hist.astype(np.float32)
    hist = hist[hist > 0]
    if hist.size == 0:
        return 0.0
    irregularity = float(np.std(hist) / (np.mean(hist) + 1e-6))
    return float(np.clip(irregularity, 0.0, 1.0))
