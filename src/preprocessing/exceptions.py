from __future__ import annotations


class PreprocessingError(Exception):
    """Base exception for preprocessing failures."""


class MissingFileError(PreprocessingError):
    """Raised when the image path does not exist or is not readable."""


class InvalidImageError(PreprocessingError):
    """Raised when the image is malformed or unsupported."""
