from __future__ import annotations

import numpy as np


def compute_brightness_stats(gray: np.ndarray) -> dict[str, float]:
    """Return mean brightness and brightness standard deviation for a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    return {
        "mean_brightness": float(np.mean(image) / 255.0),
        "brightness_std": float(np.std(image) / 255.0),
    }
