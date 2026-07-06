from __future__ import annotations

import numpy as np


def detect_spectral_peaks(spectrum: np.ndarray) -> list[tuple[float, float, float]]:
    """Return a small list of strong spectral peaks."""
    values = np.asarray(spectrum, dtype=np.float32)
    if values.ndim != 2:
        raise ValueError("spectrum must be a 2D array")

    mask = values > np.percentile(values, 90)
    coords = np.argwhere(mask)
    peaks: list[tuple[float, float, float]] = []
    for row, col in coords:
        peaks.append((float(row), float(col), float(values[row, col])))
    peaks.sort(key=lambda item: item[2], reverse=True)
    return peaks[:8]
