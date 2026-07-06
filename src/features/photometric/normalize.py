from __future__ import annotations

import numpy as np


def normalize_photometric_value(value: float) -> float:
    """Clamp a photometric feature to the unit interval."""
    return float(np.clip(value, 0.0, 1.0))
