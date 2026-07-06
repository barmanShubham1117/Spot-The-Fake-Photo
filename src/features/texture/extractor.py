from __future__ import annotations

from typing import List

import numpy as np

from src.features.texture.entropy import compute_entropy
from src.features.texture.feature_vector import TextureFeature, TextureFeatureVector
from src.features.texture.glcm import compute_glcm
from src.features.texture.lbp import compute_lbp
from src.features.texture.normalize import normalize_texture_value
from src.features.texture.statistics import compute_local_variance, compute_texture_uniformity
from src.preprocessing.pipeline import ProcessedImage


def compute_texture_summary(gray: np.ndarray) -> dict[str, float]:
    """Return the main texture statistics for a grayscale image."""
    lbp = compute_lbp(gray)
    glcm = compute_glcm(gray)
    entropy = compute_entropy(gray)
    local_variance = compute_local_variance(gray)
    uniformity = compute_texture_uniformity(gray)

    histogram, _ = np.histogram(lbp, bins=256, range=(0, 255))
    histogram = histogram.astype(np.float32)
    positive = histogram[histogram > 0]
    if positive.size == 0:
        uniform_pattern_ratio = 0.0
        dominant_pattern_strength = 0.0
        lbp_entropy = 0.0
    else:
        probabilities = positive / positive.sum()
        uniform_pattern_ratio = float(np.sum(probabilities < 0.01) / max(len(probabilities), 1))
        dominant_pattern_strength = float(np.max(probabilities))
        lbp_entropy = float(-np.sum(probabilities * np.log2(probabilities + 1e-12)))

    return {
        "uniform_pattern_ratio": uniform_pattern_ratio,
        "lbp_entropy": lbp_entropy,
        "dominant_pattern_strength": dominant_pattern_strength,
        "glcm_contrast": glcm["contrast"],
        "glcm_correlation": glcm["correlation"],
        "glcm_homogeneity": glcm["homogeneity"],
        "glcm_energy": glcm["energy"],
        "glcm_dissimilarity": glcm["dissimilarity"],
        "global_entropy": entropy,
        "local_entropy_mean": entropy,
        "local_variance": local_variance,
        "texture_uniformity": uniformity,
    }


def extract_texture_features(image: ProcessedImage) -> TextureFeatureVector:
    """Extract twelve deterministic texture features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    summary = compute_texture_summary(gray)

    features: List[TextureFeature] = [
        TextureFeature("LBP_001", summary["uniform_pattern_ratio"], normalize_texture_value(summary["uniform_pattern_ratio"]), 0.7, {"source": "lbp_uniform_ratio"}),
        TextureFeature("LBP_002", summary["lbp_entropy"], normalize_texture_value(summary["lbp_entropy"]), 0.7, {"source": "lbp_hist_entropy"}),
        TextureFeature("LBP_003", summary["dominant_pattern_strength"], normalize_texture_value(summary["dominant_pattern_strength"]), 0.7, {"source": "dominant_pattern_strength"}),
        TextureFeature("GLCM_001", summary["glcm_contrast"], normalize_texture_value(summary["glcm_contrast"]), 0.7, {"source": "glcm_contrast"}),
        TextureFeature("GLCM_002", summary["glcm_correlation"], normalize_texture_value(summary["glcm_correlation"]), 0.7, {"source": "glcm_correlation"}),
        TextureFeature("GLCM_003", summary["glcm_homogeneity"], normalize_texture_value(summary["glcm_homogeneity"]), 0.7, {"source": "glcm_homogeneity"}),
        TextureFeature("GLCM_004", summary["glcm_energy"], normalize_texture_value(summary["glcm_energy"]), 0.7, {"source": "glcm_energy"}),
        TextureFeature("GLCM_005", summary["glcm_dissimilarity"], normalize_texture_value(summary["glcm_dissimilarity"]), 0.7, {"source": "glcm_dissimilarity"}),
        TextureFeature("ENT_001", summary["global_entropy"], normalize_texture_value(summary["global_entropy"]), 0.7, {"source": "global_entropy"}),
        TextureFeature("ENT_002", summary["local_entropy_mean"], normalize_texture_value(summary["local_entropy_mean"]), 0.7, {"source": "local_entropy_mean"}),
        TextureFeature("TEX_001", summary["local_variance"], normalize_texture_value(summary["local_variance"]), 0.7, {"source": "local_variance"}),
        TextureFeature("TEX_002", summary["texture_uniformity"], normalize_texture_value(summary["texture_uniformity"]), 0.7, {"source": "texture_uniformity"}),
    ]

    return TextureFeatureVector(features=features)
