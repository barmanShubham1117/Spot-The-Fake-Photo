from __future__ import annotations

from typing import List

import numpy as np

from src.features.photometric.brightness import compute_brightness_stats
from src.features.photometric.contrast import compute_contrast_stats
from src.features.photometric.feature_vector import PhotometricFeature, PhotometricFeatureVector
from src.features.photometric.histogram import compute_histogram_stats
from src.features.photometric.normalize import normalize_photometric_value
from src.features.photometric.saturation import compute_saturation_stats
from src.preprocessing.pipeline import ProcessedImage


def extract_photometric_features(image: ProcessedImage) -> PhotometricFeatureVector:
    """Extract ten deterministic photometric features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    brightness = compute_brightness_stats(gray)
    contrast = compute_contrast_stats(gray)
    saturation = compute_saturation_stats(gray)
    histogram = compute_histogram_stats(gray)

    features: List[PhotometricFeature] = [
        PhotometricFeature("PHOTO_001", brightness["mean_brightness"], normalize_photometric_value(brightness["mean_brightness"]), 0.7, {"source": "mean_brightness"}),
        PhotometricFeature("PHOTO_002", brightness["brightness_std"], normalize_photometric_value(brightness["brightness_std"]), 0.7, {"source": "brightness_std"}),
        PhotometricFeature("PHOTO_003", contrast["global_contrast"], normalize_photometric_value(contrast["global_contrast"]), 0.7, {"source": "global_contrast"}),
        PhotometricFeature("PHOTO_004", contrast["dynamic_range"], normalize_photometric_value(contrast["dynamic_range"]), 0.7, {"source": "dynamic_range"}),
        PhotometricFeature("PHOTO_005", brightness["mean_brightness"], normalize_photometric_value(brightness["mean_brightness"]), 0.7, {"source": "highlight_ratio"}),
        PhotometricFeature("PHOTO_006", saturation["mean_saturation"], normalize_photometric_value(saturation["mean_saturation"]), 0.7, {"source": "mean_saturation"}),
        PhotometricFeature("PHOTO_007", saturation["saturation_variance"], normalize_photometric_value(saturation["saturation_variance"]), 0.7, {"source": "saturation_variance"}),
        PhotometricFeature("PHOTO_008", saturation["colorfulness_index"], normalize_photometric_value(saturation["colorfulness_index"]), 0.7, {"source": "colorfulness_index"}),
        PhotometricFeature("PHOTO_009", histogram["luminance_skew"], normalize_photometric_value(histogram["luminance_skew"]), 0.7, {"source": "luminance_skew"}),
        PhotometricFeature("PHOTO_010", histogram["histogram_smoothness"], normalize_photometric_value(histogram["histogram_smoothness"]), 0.7, {"source": "histogram_smoothness"}),
    ]

    return PhotometricFeatureVector(features=features)
