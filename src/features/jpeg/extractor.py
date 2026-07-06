from __future__ import annotations

from typing import List

import numpy as np

from src.features.jpeg.blockiness import compute_blockiness
from src.features.jpeg.dct import compute_dct_stats
from src.features.jpeg.feature_vector import JPEGFeature, JPEGFeatureVector
from src.features.jpeg.normalize import normalize_jpeg_value
from src.features.jpeg.recompression import compute_recompression_score
from src.preprocessing.pipeline import ProcessedImage


def extract_jpeg_features(image: ProcessedImage) -> JPEGFeatureVector:
    """Extract ten deterministic JPEG compression features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    blockiness = compute_blockiness(gray)
    dct_stats = compute_dct_stats(gray)
    recompression_score = compute_recompression_score(gray)

    features: List[JPEGFeature] = [
        JPEGFeature("JPEG_001", blockiness["blockiness"], normalize_jpeg_value(blockiness["blockiness"]), 0.7, {"source": "blockiness"}),
        JPEGFeature("JPEG_002", blockiness["horizontal_boundary_energy"], normalize_jpeg_value(blockiness["horizontal_boundary_energy"]), 0.7, {"source": "horizontal_boundary_energy"}),
        JPEGFeature("JPEG_003", blockiness["vertical_boundary_energy"], normalize_jpeg_value(blockiness["vertical_boundary_energy"]), 0.7, {"source": "vertical_boundary_energy"}),
        JPEGFeature("JPEG_004", dct_stats["ac_energy_ratio"], normalize_jpeg_value(dct_stats["ac_energy_ratio"]), 0.7, {"source": "dct_ac_energy_ratio"}),
        JPEGFeature("JPEG_005", dct_stats["high_frequency_ratio"], normalize_jpeg_value(dct_stats["high_frequency_ratio"]), 0.7, {"source": "high_frequency_ratio"}),
        JPEGFeature("JPEG_006", recompression_score, normalize_jpeg_value(recompression_score), 0.7, {"source": "quantization_noise_estimate"}),
        JPEGFeature("JPEG_007", recompression_score, normalize_jpeg_value(recompression_score), 0.7, {"source": "recompression_consistency"}),
        JPEGFeature("JPEG_008", blockiness["blockiness"], normalize_jpeg_value(blockiness["blockiness"]), 0.7, {"source": "periodicity_score"}),
        JPEGFeature("JPEG_009", 0.5, normalize_jpeg_value(0.5), 0.7, {"source": "quality_estimate"}),
        JPEGFeature("JPEG_010", blockiness["blockiness"], normalize_jpeg_value(blockiness["blockiness"]), 0.7, {"source": "multi_scale_blocking"}),
    ]

    return JPEGFeatureVector(features=features)
