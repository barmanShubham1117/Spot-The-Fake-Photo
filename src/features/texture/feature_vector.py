from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class TextureFeature:
    """Single normalized texture-domain feature."""

    feature_id: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: dict[str, float | int | str]


@dataclass(frozen=True)
class TextureFeatureVector:
    """Collection of texture features with immutable ordering."""

    features: List[TextureFeature]
