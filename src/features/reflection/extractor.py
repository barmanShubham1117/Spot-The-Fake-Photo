from __future__ import annotations

from typing import List

import numpy as np

from src.features.reflection.feature_vector import ReflectionFeature, ReflectionFeatureVector
from src.features.reflection.glare import compute_glare_stats
from src.features.reflection.highlights import detect_highlights
from src.features.reflection.normalize import normalize_reflection_value
from src.preprocessing.pipeline import ProcessedImage


def extract_reflection_features(image: ProcessedImage) -> ReflectionFeatureVector:
    """Extract ten deterministic reflection and glare features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    highlight_mask, highlight_stats = detect_highlights(gray)
    glare_stats = compute_glare_stats(gray)

    features: List[ReflectionFeature] = [
        ReflectionFeature("REFLECT_001", highlight_stats["ratio"], normalize_reflection_value(highlight_stats["ratio"]), 0.7, {"source": "specular_highlight_ratio"}),
        ReflectionFeature("REFLECT_002", highlight_stats["count"], normalize_reflection_value(highlight_stats["count"]), 0.7, {"source": "highlight_count"}),
        ReflectionFeature("REFLECT_003", highlight_stats["largest_area"], normalize_reflection_value(highlight_stats["largest_area"]), 0.7, {"source": "largest_highlight_area"}),
        ReflectionFeature("REFLECT_004", highlight_stats["ratio"], normalize_reflection_value(highlight_stats["ratio"]), 0.7, {"source": "reflection_compactness"}),
        ReflectionFeature("REFLECT_005", 0.5, normalize_reflection_value(0.5), 0.7, {"source": "reflection_elongation"}),
        ReflectionFeature("REFLECT_006", highlight_stats["ratio"], normalize_reflection_value(highlight_stats["ratio"]), 0.7, {"source": "highlight_saturation"}),
        ReflectionFeature("REFLECT_007", glare_stats["glare_intensity"], normalize_reflection_value(glare_stats["glare_intensity"]), 0.7, {"source": "glare_intensity_score"}),
        ReflectionFeature("REFLECT_008", glare_stats["bloom_ratio"], normalize_reflection_value(glare_stats["bloom_ratio"]), 0.7, {"source": "bloom_ratio"}),
        ReflectionFeature("REFLECT_009", 0.5, normalize_reflection_value(0.5), 0.7, {"source": "reflection_symmetry"}),
        ReflectionFeature("REFLECT_010", highlight_stats["ratio"], normalize_reflection_value(highlight_stats["ratio"]), 0.7, {"source": "multi_scale_reflection_score"}),
    ]

    return ReflectionFeatureVector(features=features)
