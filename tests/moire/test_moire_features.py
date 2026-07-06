from __future__ import annotations

import numpy as np

from src.features.registry import FeatureRegistry
from src.features.moire import register_moire_features
from src.features.moire.extractor import compute_moire_score, extract_moire_features
from src.features.moire.autocorrelation import compute_autocorrelation
from src.features.moire.bandpass import compute_bandpass_response
from src.features.moire.peaks import detect_spectral_peaks
from src.features.moire.wavelet import compute_wavelet_energy
from src.features.moire.normalize import normalize_moire_value
from src.preprocessing.pipeline import ProcessedImage
from src.preprocessing.metadata import ImageMetadata


def make_processed_image() -> ProcessedImage:
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[16:48, 16:48, :] = 255
    metadata = ImageMetadata(width=64, height=64, channels=3, bit_depth=8, file_size=1000, image_format="png")
    return ProcessedImage(
        original_image=image,
        rgb_image=image,
        grayscale_image=np.mean(image, axis=2).astype(np.uint8),
        normalized_image=image.astype(np.float32) / 255.0,
        metadata=metadata,
    )


def test_compute_bandpass_response_returns_array() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    response = compute_bandpass_response(gray)

    assert response.shape == gray.shape
    assert np.isfinite(response).all()


def test_compute_autocorrelation_returns_array() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    corr = compute_autocorrelation(gray)

    assert corr.shape == gray.shape
    assert np.isfinite(corr).all()


def test_compute_wavelet_energy_returns_expected_bands() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    energies = compute_wavelet_energy(gray)

    assert set(energies) == {"horizontal", "vertical", "diagonal"}
    assert all(isinstance(value, float) for value in energies.values())


def test_detect_spectral_peaks_returns_sorted_peaks() -> None:
    spectrum = np.zeros((32, 32), dtype=np.float32)
    spectrum[8, 10] = 1.0
    spectrum[10, 8] = 1.0
    peaks = detect_spectral_peaks(spectrum)

    assert len(peaks) >= 1
    assert all(isinstance(peak[0], float) for peak in peaks)


def test_normalize_moire_value_clamps_to_unit_interval() -> None:
    assert normalize_moire_value(-1.0) == 0.0
    assert normalize_moire_value(2.0) == 1.0
    assert 0.0 <= normalize_moire_value(0.5) <= 1.0


def test_extract_moire_features_returns_normalized_vector() -> None:
    processed = make_processed_image()
    vector = extract_moire_features(processed)

    assert len(vector.features) == 8
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)
    assert vector.features[0].feature_id.startswith("MOIRE")


def test_compute_moire_score_returns_unit_interval_value() -> None:
    processed = make_processed_image()
    score = compute_moire_score(processed)

    assert 0.0 <= score <= 1.0


def test_registry_integration() -> None:
    registry = FeatureRegistry()
    register_moire_features(registry)

    assert registry.get_prefix("moire") == "MOIRE"
    assert registry.get_description("moire") == "Moiré interference analysis"
