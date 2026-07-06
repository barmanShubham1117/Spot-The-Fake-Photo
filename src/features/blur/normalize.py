from __future__ import annotations

import math

import numpy as np

NORMALIZATION_RANGES: dict[str, tuple[float, float, bool]] = {
    "BLUR_001": (0.0, 12.0, True),
    "BLUR_002": (0.0, 12.0, True),
    "BLUR_003": (0.0, 12.0, True),
    "BLUR_004": (0.0, 16.0, True),
    "BLUR_005": (0.0, 1.0, False),
    "BLUR_006": (0.0, 1.0, False),
    "BLUR_007": (0.0, 12.0, False),
    "BLUR_008": (0.0, 12.0, True),
}


def normalize_blur_value(feature_id: str, value: float) -> float:
    """Validate, optionally log-scale, and clamp a blur feature to [0, 1]."""
    if not math.isfinite(value):
        return 0.0

    low, high, use_log = NORMALIZATION_RANGES[feature_id]
    scaled_value = math.log1p(max(value, 0.0)) if use_log else value
    if high <= low:
        return 0.0
    normalized = (scaled_value - low) / (high - low)
    return float(np.clip(normalized, 0.0, 1.0))
