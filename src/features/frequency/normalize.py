from __future__ import annotations

import numpy as np


def normalize_value(value: float) -> float:
    """Clamp and normalize a scalar to the [0, 1] range."""
    return float(np.clip(value, 0.0, 1.0))
