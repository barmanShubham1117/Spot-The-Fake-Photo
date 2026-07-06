from __future__ import annotations

import numpy as np


def compute_dct_stats(gray: np.ndarray) -> dict[str, float]:
    """Return lightweight DCT-based statistics for a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    dct = np.fft.fft2(image)
    magnitude = np.abs(dct)
    total_energy = float(magnitude.sum())
    ac_energy = float(np.sum(magnitude[1:, 1:]))
    high_freq = float(np.sum(magnitude[image.shape[0] // 2 :, image.shape[1] // 2 :]))
    return {
        "ac_energy_ratio": ac_energy / (total_energy + 1e-6),
        "high_frequency_ratio": high_freq / (total_energy + 1e-6),
    }
