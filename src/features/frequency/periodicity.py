from __future__ import annotations

import numpy as np


def compute_periodicity(spectrum: np.ndarray) -> float:
    """Estimate periodicity as a normalized scalar."""
    values = np.asarray(spectrum, dtype=np.float32).ravel()
    if values.size == 0:
        return 0.0
    peak = float(np.max(values))
    total = float(np.sum(values))
    if total == 0.0:
        return 0.0
    return float(np.clip(peak / total, 0.0, 1.0))
