from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class MoireFeature:
    """Single normalized moiré feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class MoireFeatureVector:
    """Collection of moiré features with immutable ordering."""

    features: List[MoireFeature]
