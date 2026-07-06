# Phase 07 — Image Forensics Module (JPEG, Photometric & Reflection)

> **Phase ID:** P07  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the **Image Forensics Module**, extracting handcrafted forensic descriptors from JPEG compression artifacts, photometric characteristics, and reflection/glare cues.

This phase implements:

- **Chapter 7 – JPEG Compression Features**
- **Chapter 8 – Photometric Features**
- **Chapter 9 – Reflection & Glare Features**

---

# 2. Objectives

By the end of this phase:

- JPEG forensic features are implemented.
- Photometric features are implemented.
- Reflection & glare features are implemented.
- All outputs are normalized.
- Feature Registry is updated.
- The module is independently testable and benchmarked.

---

# 3. Scope

## In Scope

- JPEG block analysis
- DCT statistics
- Recompression estimation
- Brightness and contrast analysis
- Color statistics
- Dynamic range estimation
- Highlight detection
- Reflection analysis
- Glare and bloom estimation
- Feature normalization
- Debug visualizations
- Unit, integration, and performance tests

## Out of Scope

- Frequency analysis
- Moiré detection
- Texture analysis
- Spatial analysis
- Rule Engine
- Logistic Regression

---

# 4. Dependencies

Required:

- Phases 01–06 complete
- Chapters 7–9 specifications
- Feature Registry

---

# 5. Directory Structure

```text
src/features/
├── jpeg/
│   ├── extractor.py
│   ├── dct.py
│   ├── blockiness.py
│   ├── recompression.py
│   ├── normalize.py
│   ├── visualize.py
│   └── feature_vector.py
├── photometric/
│   ├── extractor.py
│   ├── brightness.py
│   ├── contrast.py
│   ├── saturation.py
│   ├── histogram.py
│   ├── normalize.py
│   ├── visualize.py
│   └── feature_vector.py
└── reflection/
    ├── extractor.py
    ├── highlights.py
    ├── glare.py
    ├── bloom.py
    ├── normalize.py
    ├── visualize.py
    └── feature_vector.py

tests/
├── jpeg/
├── photometric/
└── reflection/
```

---

# 6. Processing Pipeline

```text
ProcessedImage
      ↓
JPEG Analysis
      ↓
Photometric Analysis
      ↓
Reflection Analysis
      ↓
Feature Extraction
      ↓
Normalization
      ↓
ForensicsFeatureVector
```

---

# 7. Features to Implement

## JPEG Features

- JPEG_001 — Blockiness Score
- JPEG_002 — Horizontal Boundary Energy
- JPEG_003 — Vertical Boundary Energy
- JPEG_004 — DCT AC Energy Ratio
- JPEG_005 — High-Frequency DCT Ratio
- JPEG_006 — Quantization Noise Estimate
- JPEG_007 — Recompression Consistency Score
- JPEG_008 — 8×8 Periodicity Score
- JPEG_009 — Compression Quality Estimate
- JPEG_010 — Multi-scale Blocking Score

## Photometric Features

- PHOTO_001 — Mean Brightness
- PHOTO_002 — Brightness Standard Deviation
- PHOTO_003 — Global Contrast
- PHOTO_004 — Dynamic Range
- PHOTO_005 — Highlight Ratio
- PHOTO_006 — Mean Saturation
- PHOTO_007 — Saturation Variance
- PHOTO_008 — Colorfulness Index
- PHOTO_009 — LAB Luminance Skew
- PHOTO_010 — Histogram Smoothness

## Reflection Features

- REFLECT_001 — Specular Highlight Ratio
- REFLECT_002 — Highlight Count
- REFLECT_003 — Largest Highlight Area
- REFLECT_004 — Reflection Compactness
- REFLECT_005 — Reflection Elongation
- REFLECT_006 — Highlight Saturation
- REFLECT_007 — Glare Intensity Score
- REFLECT_008 — Bloom Ratio
- REFLECT_009 — Reflection Symmetry
- REFLECT_010 — Multi-scale Reflection Score

Implement every feature exactly as specified in Chapters 7–9.

---

# 8. Public Interfaces

```python
extract_jpeg_features(image: ProcessedImage) -> JPEGFeatureVector

extract_photometric_features(image: ProcessedImage) -> PhotometricFeatureVector

extract_reflection_features(image: ProcessedImage) -> ReflectionFeatureVector

extract_forensics_features(image: ProcessedImage) -> ForensicsFeatureVector
```

---

# 9. Data Contracts

Each feature vector contains:

- Feature ID
- Raw value
- Normalized value
- Confidence
- Metadata

`ForensicsFeatureVector` concatenates JPEG, Photometric, and Reflection vectors while preserving immutable feature ordering.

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

Normalization parameters are loaded from configuration.

---

# 11. Debug Visualizations

Development mode should generate:

- JPEG blockiness map
- DCT coefficient histogram
- Brightness histogram
- Saturation histogram
- Highlight mask
- Reflection overlay
- Bloom heatmap
- Forensics summary dashboard

Disabled during production inference.

---

# 12. Performance Targets

| Component | Target |
|-----------|-------:|
| JPEG Analysis | <8 ms |
| Photometric Analysis | <7 ms |
| Reflection Analysis | <7 ms |
| Total Module | <18 ms |

CPU only.

---

# 13. Testing

### Unit Tests

- JPEG block detection
- DCT statistics
- Brightness and contrast
- Saturation statistics
- Reflection segmentation
- Glare estimation
- Normalization
- Deterministic output

### Integration Tests

- End-to-end extraction
- Registry integration
- Feature ordering

### Performance Tests

- Latency
- Memory usage
- CPU benchmark

---

# 14. Acceptance Criteria

- All Chapter 7, 8, and 9 features implemented.
- Outputs normalized to [0,1].
- Deterministic behavior.
- Feature Registry updated.
- Tests pass.
- Benchmarks meet targets.
- Debug visualizations available.

---

# 15. Definition of Done

- [ ] JPEG module implemented
- [ ] Photometric module implemented
- [ ] Reflection module implemented
- [ ] All JPEG_* features implemented
- [ ] All PHOTO_* features implemented
- [ ] All REFLECT_* features implemented
- [ ] Public APIs documented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Feature Registry updated
- [ ] Progress tracker updated

---

# 16. Deliverables

- Complete Image Forensics module
- JPEGFeatureVector
- PhotometricFeatureVector
- ReflectionFeatureVector
- ForensicsFeatureVector
- Visualization utilities
- Automated test suite
- Benchmark report
- Production-ready API for downstream feature fusion
