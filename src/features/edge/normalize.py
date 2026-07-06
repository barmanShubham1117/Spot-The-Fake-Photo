from __future__ import annotations

import math

import numpy as np

NORMALIZATION_RANGES: dict[str, tuple[float, float, bool]] = {
    "EDGE_001": (0.0, 0.35, False),
    "EDGE_002": (0.0, 180.0, False),
    "EDGE_003": (0.0, 220.0, False),
    "EDGE_004": (0.0, 1.0, False),
    "EDGE_005": (0.0, 1.0, False),
    "EDGE_006": (0.0, 1.0, False),
    "EDGE_007": (0.0, 1.0, False),
    "EDGE_008": (0.0, 0.25, False),
    "EDGE_009": (0.0, 12.0, True),
    "EDGE_010": (0.0, 0.35, False),
}


def normalize_edge_value(feature_id: str, value: float) -> float:
    """Validate, optionally log-scale, and clamp an edge feature to [0, 1]."""
    if not math.isfinite(value):
        return 0.0

    low, high, use_log = NORMALIZATION_RANGES[feature_id]
    scaled_value = math.log1p(max(value, 0.0)) if use_log else value
    if high <= low:
        return 0.0
    normalized = (scaled_value - low) / (high - low)
    return float(np.clip(normalized, 0.0, 1.0))
