# Phase 03 — Frequency Analysis Module

> **Phase ID:** P03  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the complete **Frequency Analysis Module**, providing deterministic, explainable handcrafted features derived from the image frequency domain.

This module implements the specifications defined in **Chapter 2 – Frequency Domain Features (FFT, Power Spectrum, Periodicity)**.

---

# 2. Objectives

By the end of this phase:

- A reusable frequency feature extractor exists.
- FFT, Power Spectrum and Periodicity features are implemented.
- All outputs are normalized.
- Every feature is independently unit tested.
- The module integrates with the Feature Registry.
- The module is benchmarked for CPU inference.

---

# 3. Scope

## In Scope

- 2D FFT
- FFT Shift
- Magnitude Spectrum
- Log Spectrum
- Power Spectrum
- Radial Spectrum
- Frequency masks
- Peak detection
- Periodicity analysis
- Frequency feature normalization
- Debug visualizations
- Unit, integration and performance tests

## Out of Scope

- Moiré detection
- Texture features
- Edge features
- Blur features
- Rule Engine
- Logistic Regression

---

# 4. Dependencies

Required:

- Phase 01 complete
- Phase 02 complete
- Chapter 2 specification
- Feature Registry skeleton

---

# 5. Directory Structure

```text
src/features/frequency/
├── __init__.py
├── extractor.py
├── fft.py
├── spectrum.py
├── periodicity.py
├── masks.py
├── peaks.py
├── normalize.py
├── visualize.py
├── feature_vector.py
└── exceptions.py

tests/frequency/
```

---

# 6. Processing Pipeline

```text
ProcessedImage
      ↓
Grayscale
      ↓
Hann Window
      ↓
FFT
      ↓
FFT Shift
      ↓
Magnitude
      ↓
Power Spectrum
      ↓
Feature Extraction
      ↓
Normalization
      ↓
FrequencyFeatureVector
```

---

# 7. Features to Implement

| ID | Feature |
|----|---------|
| FFT_001 | FFT Peak Density |
| FFT_002 | High Frequency Energy Ratio |
| FFT_003 | Radial Energy Distribution |
| FFT_004 | Spectral Entropy |
| FFT_005 | Dominant Frequency Strength |
| PS_001 | Ring Energy Ratio |
| PS_002 | Angular Energy Distribution |
| PS_003 | Band Energy Ratio |
| PER_001 | Autocorrelation Periodicity |
| PER_002 | Grid Regularity |

Implement each feature exactly as defined in Chapter 2.

---

# 8. Public Interfaces

```python
extract_frequency_features(image: ProcessedImage) -> FrequencyFeatureVector

compute_fft(gray: np.ndarray) -> np.ndarray

compute_power_spectrum(fft: np.ndarray) -> np.ndarray

compute_periodicity(spectrum: np.ndarray) -> float
```

---

# 9. Data Contract

`FrequencyFeatureVector` must contain:

- Feature ID
- Raw value
- Normalized value
- Confidence
- Metadata

Output ordering must remain immutable.

---

# 10. Normalization

Every feature:

```text
Raw
 ↓
Validate
 ↓
Clamp
 ↓
Normalize
 ↓
[0,1]
```

No raw values are exposed to downstream modules.

---

# 11. Debug Visualizations

Development mode should generate:

- FFT magnitude image
- Log spectrum
- Power spectrum
- Radial energy plot
- Peak overlay
- Autocorrelation map

Disabled during production inference.

---

# 12. Performance Targets

| Component | Target |
|-----------|-------:|
| FFT | <5 ms |
| Spectrum | <2 ms |
| Feature Extraction | <3 ms |
| Total Module | <10 ms |

CPU only.

---

# 13. Testing

Unit Tests

- FFT correctness
- Spectrum generation
- Peak detection
- Normalization
- Feature determinism

Integration Tests

- End-to-end extraction
- Feature ordering
- Registry integration

Performance Tests

- Average latency
- Memory usage

---

# 14. Acceptance Criteria

- All 10 frequency features implemented.
- Outputs normalized to [0,1].
- Deterministic results.
- Feature Registry updated.
- Tests pass.
- Benchmarks meet target.
- Debug visualizations available.

---

# 15. Definition of Done

- [ ] FFT pipeline implemented
- [ ] Power Spectrum implemented
- [ ] Periodicity analysis implemented
- [ ] All Chapter 2 features implemented
- [ ] Public API documented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Feature Registry updated
- [ ] Progress tracker updated

---

# 16. Deliverables

- Frequency feature extraction module
- Frequency feature vector
- Visualization utilities
- Complete automated test suite
- Benchmark report
- Production-ready API for downstream Rule Engine and Logistic Regression
