from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class EdgeFeature:
    """Single normalized edge and gradient feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class EdgeFeatureVector:
    """Collection of edge features with immutable ordering."""

    features: Tuple[EdgeFeature, ...]
