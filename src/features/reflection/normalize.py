from __future__ import annotations

import numpy as np


def normalize_reflection_value(value: float) -> float:
    """Clamp a reflection-related scalar into the unit interval."""
    return float(np.clip(value, 0.0, 1.0))
