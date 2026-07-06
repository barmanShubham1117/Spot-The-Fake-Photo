from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class BlurFeature:
    """Single normalized blur and focus feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class BlurFeatureVector:
    """Collection of blur features with immutable ordering."""

    features: Tuple[BlurFeature, ...]
