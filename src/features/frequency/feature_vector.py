from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class FrequencyFeature:
    """Single normalized frequency-domain feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class FrequencyFeatureVector:
    """Collection of frequency features with immutable ordering."""

    features: List[FrequencyFeature]
