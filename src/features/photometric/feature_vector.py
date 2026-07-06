from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class PhotometricFeature:
    """Single normalized photometric feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class PhotometricFeatureVector:
    """Collection of photometric features with immutable ordering."""

    features: List[PhotometricFeature]
