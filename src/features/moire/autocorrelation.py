from __future__ import annotations

import numpy as np


def compute_autocorrelation(gray: np.ndarray) -> np.ndarray:
    """Compute a simple autocorrelation map for a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    fft = np.fft.fft2(image)
    spectrum = np.abs(fft) ** 2
    corr = np.fft.ifft2(spectrum).real
    return np.fft.fftshift(corr)
