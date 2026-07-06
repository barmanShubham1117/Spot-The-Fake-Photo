from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
import pytest

from src.preprocessing.exceptions import (
    InvalidImageError,
    MissingFileError,
)
from src.preprocessing.loader import load_image
from src.preprocessing.metadata import extract_metadata
from src.preprocessing.normalize import normalize_image
from src.preprocessing.pipeline import ProcessedImage, preprocess
from src.preprocessing.resize import resize_image
from src.preprocessing.validator import validate_image
from src.preprocessing.colorspace import to_grayscale, to_rgb


@pytest.fixture
def sample_image() -> np.ndarray:
    image = np.zeros((32, 64, 3), dtype=np.uint8)
    image[:, :, 0] = 100
    image[:, :, 1] = 150
    image[:, :, 2] = 200
    return image


def test_preprocess_returns_processed_image_for_valid_image(tmp_path: Path, sample_image: np.ndarray) -> None:
    image_path = tmp_path / "sample.png"
    cv2.imwrite(str(image_path), sample_image)

    result = preprocess(image_path)

    assert isinstance(result, ProcessedImage)
    assert result.rgb_image.shape[0] > 0
    assert result.grayscale_image.shape[0] > 0
    assert result.normalized_image.dtype == np.float32
    assert result.normalized_image.min() >= 0.0
    assert result.normalized_image.max() <= 1.0


def test_preprocess_raises_for_missing_file(tmp_path: Path) -> None:
    missing_path = tmp_path / "missing.png"

    with pytest.raises(MissingFileError):
        preprocess(missing_path)


def test_validate_image_rejects_invalid_dimensions() -> None:
    with pytest.raises(InvalidImageError):
        validate_image(np.zeros((0, 10, 3), dtype=np.uint8))


def test_validate_image_rejects_invalid_dtype() -> None:
    with pytest.raises(InvalidImageError):
        validate_image(np.zeros((10, 10), dtype=object))


def test_resize_image_returns_expected_shape(sample_image: np.ndarray) -> None:
    resized = resize_image(sample_image, target_size=(256, 256))

    assert resized.shape == (256, 256, 3)


def test_normalize_image_scales_uint8_to_float32(sample_image: np.ndarray) -> None:
    normalized = normalize_image(sample_image)

    assert normalized.dtype == np.float32
    assert normalized.min() >= 0.0
    assert normalized.max() <= 1.0


def test_to_grayscale_and_to_rgb_conversions(sample_image: np.ndarray) -> None:
    grayscale = to_grayscale(sample_image)
    rgb = to_rgb(sample_image)

    assert grayscale.ndim == 2
    assert rgb.shape == sample_image.shape


def test_extract_metadata_returns_expected_fields(tmp_path: Path, sample_image: np.ndarray) -> None:
    image_path = tmp_path / "metadata.png"
    cv2.imwrite(str(image_path), sample_image)

    metadata = extract_metadata(image_path)

    assert metadata.width == sample_image.shape[1]
    assert metadata.height == sample_image.shape[0]
    assert metadata.channels == sample_image.shape[2]
    assert metadata.file_size > 0


def test_preprocess_is_deterministic(tmp_path: Path, sample_image: np.ndarray) -> None:
    image_path = tmp_path / "deterministic.png"
    cv2.imwrite(str(image_path), sample_image)

    first = preprocess(image_path)
    second = preprocess(image_path)

    np.testing.assert_array_equal(first.normalized_image, second.normalized_image)
