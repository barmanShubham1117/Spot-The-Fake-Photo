from __future__ import annotations

import numpy as np


def compute_wavelet_energy(gray: np.ndarray) -> dict[str, float]:
    """Return simple wavelet-like energy estimates for three detail bands."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    bands = {
        "horizontal": np.abs(np.diff(image, axis=1)).mean(),
        "vertical": np.abs(np.diff(image, axis=0)).mean(),
        "diagonal": np.abs(np.diff(np.diff(image, axis=0), axis=1)).mean(),
    }
    return {name: float(value) for name, value in bands.items()}
