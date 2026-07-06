from __future__ import annotations

import numpy as np


def compute_periodicity(spectrum: np.ndarray) -> float:
    """Estimate periodicity by measuring energy outside the low-frequency center."""
    values = np.asarray(spectrum, dtype=np.float32)
    if values.size == 0:
        return 0.0

    total = float(np.sum(values))
    if total == 0.0:
        return 0.0

    center_y, center_x = values.shape[0] // 2, values.shape[1] // 2
    radius = max(1, min(values.shape) // 8)
    mask = np.ones(values.shape, dtype=bool)
    mask[
        max(0, center_y - radius) : min(values.shape[0], center_y + radius + 1),
        max(0, center_x - radius) : min(values.shape[1], center_x + radius + 1),
    ] = False

    outside_energy = float(np.sum(values[mask]))
    return float(np.clip(outside_energy / total, 0.0, 1.0))
