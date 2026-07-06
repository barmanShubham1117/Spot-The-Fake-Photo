from __future__ import annotations

import numpy as np


def compute_fft(gray: np.ndarray) -> np.ndarray:
    """Compute the shifted 2D FFT of a grayscale image."""
    gray_array = gray.astype(np.float32)
    fft = np.fft.fft2(gray_array)
    return np.fft.fftshift(fft)
