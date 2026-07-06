# Phase 06 — Spatial Analysis Module (Edge & Blur)

> **Phase ID:** P06  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the **Spatial Analysis Module**, combining edge, gradient, blur, and focus analysis into a unified feature extraction pipeline.

This phase implements the specifications defined in:

- **Chapter 5 – Edge & Gradient Features**
- **Chapter 6 – Blur & Focus Features**

---

# 2. Objectives

By the end of this phase:

- A reusable spatial feature extractor exists.
- Edge, gradient, blur and focus metrics are implemented.
- All features are normalized and registered.
- The module is independently testable and benchmarked.
- The module integrates with the Feature Registry.

---

# 3. Scope

## In Scope

- Sobel gradients
- Scharr gradients (optional)
- Canny edge detection
- Laplacian sharpness
- Gradient statistics
- Edge connectivity
- Blur estimation
- Focus estimation
- Multi-scale sharpness
- Feature normalization
- Debug visualizations
- Unit, integration and performance tests

## Out of Scope

- Frequency analysis
- Moiré detection
- Texture analysis
- JPEG analysis
- Reflection analysis
- Rule Engine
- Logistic Regression

---

# 4. Dependencies

Required:

- Phase 01 complete
- Phase 02 complete
- Phases 03–05 complete
- Chapter 5 specification
- Chapter 6 specification
- Feature Registry

---

# 5. Directory Structure

```text
src/features/
├── edge/
│   ├── __init__.py
│   ├── extractor.py
│   ├── gradients.py
│   ├── canny.py
│   ├── laplacian.py
│   ├── connectivity.py
│   ├── normalize.py
│   ├── visualize.py
│   └── feature_vector.py
└── blur/
    ├── __init__.py
    ├── extractor.py
    ├── laplacian.py
    ├── tenengrad.py
    ├── brenner.py
    ├── focus.py
    ├── normalize.py
    ├── visualize.py
    └── feature_vector.py

tests/
├── edge/
└── blur/
```

---

# 6. Processing Pipeline

```text
ProcessedImage
      ↓
Grayscale
      ↓
Gradient Operators
      ↓
Edge Detection
      ↓
Sharpness Metrics
      ↓
Blur Estimation
      ↓
Feature Extraction
      ↓
Normalization
      ↓
SpatialFeatureVector
```

---

# 7. Features to Implement

## Edge & Gradient

| ID | Feature |
|----|---------|
| EDGE_001 | Edge Density |
| EDGE_002 | Mean Gradient Magnitude |
| EDGE_003 | Gradient Magnitude Std |
| EDGE_004 | Gradient Orientation Entropy |
| EDGE_005 | Dominant Orientation Ratio |
| EDGE_006 | Edge Continuity Score |
| EDGE_007 | Long Edge Ratio |
| EDGE_008 | Edge Fragmentation |
| EDGE_009 | Laplacian Sharpness |
| EDGE_010 | Multi-scale Edge Density |

## Blur & Focus

| ID | Feature |
|----|---------|
| BLUR_001 | Variance of Laplacian |
| BLUR_002 | Tenengrad Sharpness |
| BLUR_003 | Brenner Gradient |
| BLUR_004 | Local Focus Variance |
| BLUR_005 | Sharp Region Ratio |
| BLUR_006 | Blur Consistency |
| BLUR_007 | Edge Width Estimate |
| BLUR_008 | Multi-scale Sharpness |

Implement every feature exactly as defined in Chapters 5 and 6.

---

# 8. Public Interfaces

```python
extract_edge_features(image: ProcessedImage) -> EdgeFeatureVector

extract_blur_features(image: ProcessedImage) -> BlurFeatureVector

extract_spatial_features(image: ProcessedImage) -> SpatialFeatureVector

compute_gradients(gray: np.ndarray) -> dict

estimate_blur(gray: np.ndarray) -> dict
```

---

# 9. Data Contracts

## EdgeFeatureVector

Contains:

- Feature ID
- Raw value
- Normalized value
- Confidence
- Metadata

## BlurFeatureVector

Contains:

- Feature ID
- Raw value
- Normalized value
- Confidence
- Metadata

## SpatialFeatureVector

Concatenates EdgeFeatureVector and BlurFeatureVector while preserving immutable feature ordering.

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

Normalization parameters are configuration-driven.

---

# 11. Debug Visualizations

Development mode should generate:

- Gradient magnitude map
- Gradient orientation map
- Canny edge map
- Connected-edge visualization
- Laplacian response
- Blur heatmap
- Sharpness heatmap
- Multi-scale comparison

Disabled during production inference.

---

# 12. Performance Targets

| Component | Target |
|-----------|-------:|
| Gradient Operators | <2 ms |
| Edge Detection | <3 ms |
| Blur Estimation | <3 ms |
| Feature Extraction | <3 ms |
| Total Module | <10 ms |

CPU only.

---

# 13. Testing

### Unit Tests

- Gradient correctness
- Edge detection
- Laplacian variance
- Tenengrad
- Brenner
- Focus metrics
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

- All Chapter 5 and Chapter 6 features implemented.
- Outputs normalized to [0,1].
- Deterministic behavior.
- Feature Registry updated.
- Tests pass.
- Benchmarks meet targets.
- Debug visualizations available.

---

# 15. Definition of Done

- [ ] Edge module implemented
- [ ] Blur module implemented
- [ ] All EDGE_* features implemented
- [ ] All BLUR_* features implemented
- [ ] Public APIs documented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Feature Registry updated
- [ ] Progress tracker updated

---

# 16. Deliverables

- Complete Spatial Analysis module
- EdgeFeatureVector
- BlurFeatureVector
- SpatialFeatureVector
- Visualization utilities
- Automated test suite
- Benchmark report
- Production-ready API for downstream feature fusion
