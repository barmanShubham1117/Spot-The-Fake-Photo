# Phase 04 — Moiré Detection Module

> **Phase ID:** P04  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the complete **Moiré Detection Module**, providing deterministic handcrafted features that identify interference patterns created when a camera photographs a digital display.

This phase implements the specifications defined in **Chapter 3 – Moiré Detection Features**.

---

# 2. Objectives

By the end of this phase:

- A reusable moiré feature extractor is implemented.
- Frequency interference descriptors are extracted.
- Wavelet and autocorrelation based measurements are available.
- All features are normalized.
- The module integrates with the Feature Registry.
- CPU performance targets are met.

---

# 3. Scope

## In Scope

- Band-pass filtering
- Autocorrelation
- Spectral peak detection
- Wavelet analysis
- Multi-scale analysis
- Moiré feature normalization
- Debug visualizations
- Unit, integration and performance tests

## Out of Scope

- Frequency module
- Texture module
- Rule Engine
- Logistic Regression

---

# 4. Dependencies

Required:

- Phase 01 complete
- Phase 02 complete
- Phase 03 complete
- Chapter 3 specification
- Feature Registry

---

# 5. Directory Structure

```text
src/features/moire/
├── __init__.py
├── extractor.py
├── autocorrelation.py
├── bandpass.py
├── peaks.py
├── wavelet.py
├── multiscale.py
├── normalize.py
├── visualize.py
├── feature_vector.py
└── exceptions.py

tests/moire/
```

---

# 6. Processing Pipeline

```text
ProcessedImage
      ↓
Grayscale
      ↓
FFT / Wavelet
      ↓
Band-pass Filtering
      ↓
Autocorrelation
      ↓
Peak Analysis
      ↓
Feature Extraction
      ↓
Normalization
      ↓
MoireFeatureVector
```

---

# 7. Features to Implement

| ID | Feature |
|----|---------|
| MOIRE_001 | Moiré Energy Score |
| MOIRE_002 | Periodicity Strength |
| MOIRE_003 | Wavelet Band Energy |
| MOIRE_004 | Peak Regularity |
| MOIRE_005 | Peak Symmetry |
| MOIRE_006 | Directional Consistency |
| MOIRE_007 | Interference Contrast |
| MOIRE_008 | Multi-scale Moiré Score |

Implement every feature exactly as defined in Chapter 3.

---

# 8. Public Interfaces

```python
extract_moire_features(image: ProcessedImage) -> MoireFeatureVector

compute_autocorrelation(gray: np.ndarray) -> np.ndarray

compute_wavelet_energy(gray: np.ndarray) -> dict

compute_moire_score(image: ProcessedImage) -> float
```

---

# 9. Data Contract

`MoireFeatureVector` contains:

- Feature ID
- Raw value
- Normalized value
- Confidence
- Metadata

Feature ordering must remain immutable.

---

# 10. Normalization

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

Normalization parameters come from configuration.

---

# 11. Debug Visualizations

Development mode should generate:

- Band-pass response
- Wavelet detail maps
- Autocorrelation heatmap
- Spectral peak overlay
- Angular energy histogram
- Multi-scale comparison

Disabled during production inference.

---

# 12. Performance Targets

| Component | Target |
|-----------|-------:|
| Wavelet / FFT | <6 ms |
| Autocorrelation | <2 ms |
| Feature Extraction | <4 ms |
| Total Module | <12 ms |

CPU only.

---

# 13. Testing

### Unit Tests

- Band-pass filtering
- Autocorrelation correctness
- Wavelet statistics
- Peak detection
- Normalization
- Deterministic output

### Integration Tests

- End-to-end feature extraction
- Registry integration
- Feature ordering

### Performance Tests

- Average latency
- Memory usage
- CPU benchmark

---

# 14. Acceptance Criteria

- All eight Chapter 3 features implemented.
- Outputs normalized to [0,1].
- Deterministic behavior.
- Registry updated.
- Tests pass.
- Benchmarks meet targets.
- Debug visualizations available.

---

# 15. Definition of Done

- [ ] Band-pass filtering implemented
- [ ] Autocorrelation implemented
- [ ] Wavelet analysis implemented
- [ ] Multi-scale analysis implemented
- [ ] All MOIRE_* features implemented
- [ ] Public API documented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Feature Registry updated
- [ ] Progress tracker updated

---

# 16. Deliverables

- Complete Moiré detection module
- Moiré feature vector
- Visualization utilities
- Automated test suite
- Benchmark report
- Production-ready API for downstream feature fusion
