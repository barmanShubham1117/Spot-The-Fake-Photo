from __future__ import annotations

import numpy as np

from src.features.registry import FeatureRegistry
from src.features.frequency import register_frequency_features
from src.features.frequency.extractor import extract_frequency_features
from src.features.frequency.fft import compute_fft
from src.features.frequency.spectrum import compute_power_spectrum
from src.features.frequency.periodicity import compute_periodicity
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


def test_compute_fft_returns_complex_array() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    fft = compute_fft(gray)

    assert fft.shape == gray.shape
    assert np.iscomplexobj(fft)


def test_compute_power_spectrum_returns_nonnegative_array() -> None:
    fft = np.fft.fft2(np.zeros((16, 16), dtype=np.float32))
    spectrum = compute_power_spectrum(fft)

    assert spectrum.shape == fft.shape
    assert np.all(spectrum >= 0)


def test_compute_periodicity_returns_float() -> None:
    spectrum = np.ones((32, 32), dtype=np.float32)
    value = compute_periodicity(spectrum)

    assert isinstance(value, float)
    assert 0.0 <= value <= 1.0


def test_extract_frequency_features_returns_normalized_vector() -> None:
    processed = make_processed_image()
    vector = extract_frequency_features(processed)

    assert len(vector.features) == 10
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)
    assert vector.features[0].feature_id.startswith("FFT")
    assert vector.features[-1].feature_id.startswith("PER")


def test_periodic_pattern_yields_higher_frequency_periodicity_than_smooth_image() -> None:
    smooth_gray = np.full((64, 64), 128, dtype=np.uint8)
    periodic_gray = np.zeros((64, 64), dtype=np.uint8)
    periodic_gray[::8, ::8] = 255

    smooth_processed = ProcessedImage(
        original_image=np.repeat(smooth_gray[:, :, None], 3, axis=2),
        rgb_image=np.repeat(smooth_gray[:, :, None], 3, axis=2),
        grayscale_image=smooth_gray,
        normalized_image=smooth_gray.astype(np.float32) / 255.0,
        metadata=ImageMetadata(width=64, height=64, channels=3, bit_depth=8, file_size=1000, image_format="png"),
    )
    periodic_processed = ProcessedImage(
        original_image=np.repeat(periodic_gray[:, :, None], 3, axis=2),
        rgb_image=np.repeat(periodic_gray[:, :, None], 3, axis=2),
        grayscale_image=periodic_gray,
        normalized_image=periodic_gray.astype(np.float32) / 255.0,
        metadata=ImageMetadata(width=64, height=64, channels=3, bit_depth=8, file_size=1000, image_format="png"),
    )

    smooth_vector = extract_frequency_features(smooth_processed)
    periodic_vector = extract_frequency_features(periodic_processed)

    assert periodic_vector.features[-1].normalized_value > smooth_vector.features[-1].normalized_value


def test_registry_integration() -> None:
    registry = FeatureRegistry()
    register_frequency_features(registry)

    assert registry.get_prefix("frequency") == "FFT"
    assert registry.get_description("frequency") == "Frequency-domain analysis"
