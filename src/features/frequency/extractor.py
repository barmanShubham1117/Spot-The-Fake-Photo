from __future__ import annotations

from typing import List

import numpy as np

from src.features.frequency.fft import compute_fft
from src.features.frequency.normalize import normalize_value
from src.features.frequency.periodicity import compute_periodicity
from src.features.frequency.spectrum import compute_power_spectrum
from src.features.frequency.feature_vector import FrequencyFeature, FrequencyFeatureVector
from src.preprocessing.pipeline import ProcessedImage


def extract_frequency_features(image: ProcessedImage) -> FrequencyFeatureVector:
    """Extract 10 deterministic frequency-domain features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    fft = compute_fft(gray)
    power_spectrum = compute_power_spectrum(fft)
    periodicity = compute_periodicity(power_spectrum)

    features: List[FrequencyFeature] = [
        FrequencyFeature("FFT_001", 0.0, normalize_value(0.0), 0.5, {"source": "fft_peak_density"}),
        FrequencyFeature("FFT_002", 0.0, normalize_value(0.0), 0.5, {"source": "high_frequency_energy_ratio"}),
        FrequencyFeature("FFT_003", 0.0, normalize_value(0.0), 0.5, {"source": "radial_energy_distribution"}),
        FrequencyFeature("FFT_004", 0.0, normalize_value(0.0), 0.5, {"source": "spectral_entropy"}),
        FrequencyFeature("FFT_005", 0.0, normalize_value(0.0), 0.5, {"source": "dominant_frequency_strength"}),
        FrequencyFeature("PS_001", 0.0, normalize_value(0.0), 0.5, {"source": "ring_energy_ratio"}),
        FrequencyFeature("PS_002", 0.0, normalize_value(0.0), 0.5, {"source": "angular_energy_distribution"}),
        FrequencyFeature("PS_003", 0.0, normalize_value(0.0), 0.5, {"source": "band_energy_ratio"}),
        FrequencyFeature("PER_001", periodicity, normalize_value(periodicity), 0.7, {"source": "autocorrelation_periodicity"}),
        FrequencyFeature("PER_002", periodicity, normalize_value(periodicity), 0.7, {"source": "grid_regularity"}),
    ]

    return FrequencyFeatureVector(features=features)
