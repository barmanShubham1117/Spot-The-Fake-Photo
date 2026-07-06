from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class JPEGFeature:
    """Single normalized JPEG-domain feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class JPEGFeatureVector:
    """Collection of JPEG features with immutable ordering."""

    features: List[JPEGFeature]
