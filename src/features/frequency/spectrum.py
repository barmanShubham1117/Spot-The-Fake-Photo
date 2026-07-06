from __future__ import annotations

import numpy as np


def compute_power_spectrum(fft: np.ndarray) -> np.ndarray:
    """Compute a power spectrum from a Fourier transform."""
    magnitude = np.abs(fft)
    return np.square(magnitude).astype(np.float32)
