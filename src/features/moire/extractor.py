from __future__ import annotations

from typing import List

import numpy as np

from src.features.moire.autocorrelation import compute_autocorrelation
from src.features.moire.bandpass import compute_bandpass_response
from src.features.moire.feature_vector import MoireFeature, MoireFeatureVector
from src.features.moire.multiscale import compute_multiscale_score
from src.features.moire.normalize import normalize_moire_value
from src.features.moire.peaks import detect_spectral_peaks
from src.features.moire.wavelet import compute_wavelet_energy
from src.preprocessing.pipeline import ProcessedImage


def compute_moire_score(image: ProcessedImage) -> float:
    """Return a scalar moiré-score summary for downstream rule logic."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    bandpass = compute_bandpass_response(gray)
    autocorr = compute_autocorrelation(gray)
    moire_score = float(np.mean(bandpass)) / (float(np.mean(np.abs(autocorr))) + 1e-6)
    return float(normalize_moire_value(moire_score))


def extract_moire_features(image: ProcessedImage) -> MoireFeatureVector:
    """Extract eight deterministic moiré features from a preprocessed image."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    bandpass = compute_bandpass_response(gray)
    autocorr = compute_autocorrelation(gray)
    wavelet = compute_wavelet_energy(gray)
    peaks = detect_spectral_peaks(np.abs(np.fft.fftshift(np.fft.fft2(gray))))
    peak_regularity = 1.0 / (1.0 + float(np.std([peak[0] for peak in peaks])) + 1e-6)
    peak_symmetry = 1.0 / (1.0 + float(np.std([abs(peak[0] - peak[1]) for peak in peaks])) + 1e-6)
    directional_consistency = float(np.mean(np.abs(np.fft.fftshift(np.fft.fft2(gray)))))
    interference_contrast = float(np.std(bandpass)) / (float(np.mean(bandpass)) + 1e-6)
    moire_score = float(np.mean(bandpass)) / (float(np.mean(np.abs(autocorr))) + 1e-6)
    multiscale_score = compute_multiscale_score(gray)

    features: List[MoireFeature] = [
        MoireFeature("MOIRE_001", moire_score, normalize_moire_value(moire_score), 0.7, {"source": "bandpass_energy"}),
        MoireFeature("MOIRE_002", float(np.mean(np.abs(autocorr))), normalize_moire_value(float(np.mean(np.abs(autocorr)))), 0.7, {"source": "autocorrelation"}),
        MoireFeature("MOIRE_003", sum(wavelet.values()) / 3.0, normalize_moire_value(sum(wavelet.values()) / 3.0), 0.7, {"source": "wavelet_energy"}),
        MoireFeature("MOIRE_004", peak_regularity, normalize_moire_value(peak_regularity), 0.7, {"source": "peak_regularity"}),
        MoireFeature("MOIRE_005", peak_symmetry, normalize_moire_value(peak_symmetry), 0.7, {"source": "peak_symmetry"}),
        MoireFeature("MOIRE_006", directional_consistency, normalize_moire_value(directional_consistency), 0.7, {"source": "directional_consistency"}),
        MoireFeature("MOIRE_007", interference_contrast, normalize_moire_value(interference_contrast), 0.7, {"source": "interference_contrast"}),
        MoireFeature("MOIRE_008", multiscale_score, normalize_moire_value(multiscale_score), 0.7, {"source": "multiscale_score"}),
    ]

    return MoireFeatureVector(features=features)
