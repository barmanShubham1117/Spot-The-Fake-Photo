from __future__ import annotations

from pathlib import Path

import numpy as np


def save_debug_visualizations(output_dir: str | Path, fft: np.ndarray, spectrum: np.ndarray) -> None:
    """Create placeholder debug visualizations for the frequency module."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    (output_path / "fft_debug.txt").write_text("placeholder", encoding="utf-8")
    (output_path / "spectrum_debug.txt").write_text("placeholder", encoding="utf-8")
