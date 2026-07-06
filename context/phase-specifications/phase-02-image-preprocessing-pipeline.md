# Phase 02 — Image Preprocessing Pipeline

> **Phase ID:** P02  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement a deterministic, reusable image preprocessing pipeline that produces standardized images for every downstream feature extraction module.

This phase establishes the single source of truth for image loading, validation, resizing, normalization, and color-space conversion.

---

# 2. Objectives

By the end of this phase:

- All supported images can be loaded safely.
- Images are validated before processing.
- Images are converted into a canonical representation.
- Every feature module consumes the same preprocessed image.
- The preprocessing pipeline is deterministic and benchmarked.

---

# 3. Scope

## In Scope

- Image loading
- File validation
- Image validation
- EXIF orientation correction
- RGB/BGR conversion
- Grayscale conversion
- Image resizing
- Aspect-ratio handling
- Intensity normalization
- Optional denoising
- Image metadata extraction
- Preprocessing configuration
- Unit and integration tests
- Performance benchmarking

## Out of Scope

- Feature extraction
- Rule Engine
- Logistic Regression
- Model training
- UI

---

# 4. Dependencies

- Phase 01 completed
- `architecture.md`
- `code-standards.md`
- `ai-workflow-rules.md`

---

# 5. Target Directory Structure

```text
src/
└── preprocessing/
    ├── __init__.py
    ├── loader.py
    ├── validator.py
    ├── orientation.py
    ├── resize.py
    ├── colorspace.py
    ├── normalize.py
    ├── denoise.py
    ├── metadata.py
    ├── pipeline.py
    └── exceptions.py

tests/
└── preprocessing/
```

---

# 6. Processing Pipeline

```text
Image Path
    ↓
File Validation
    ↓
Image Loading
    ↓
Orientation Correction
    ↓
Image Validation
    ↓
Resize
    ↓
Color-space Conversion
    ↓
Normalization
    ↓
Optional Denoising
    ↓
Metadata Extraction
    ↓
ProcessedImage
```

---

# 7. Functional Requirements

## Image Loader

Responsibilities:

- Load PNG/JPEG/JPG/BMP
- Reject unsupported formats
- Return NumPy array
- Preserve bit depth where possible

---

## Image Validator

Validate:

- File exists
- Readable image
- Non-zero dimensions
- Supported dtype
- Valid channel count
- Not corrupted

Raise descriptive exceptions on failure.

---

## Orientation Correction

Apply EXIF orientation before any resizing.

Output image must always be upright.

---

## Resize

Default inference size:

```text
256 × 256
```

Requirements:

- Preserve aspect ratio where configured
- Configurable interpolation
- Deterministic output

---

## Color-space Conversion

Support:

- RGB
- BGR
- Grayscale
- HSV
- LAB

Expose helper functions only.

---

## Normalization

Support:

- uint8 → float32
- Range [0,1]
- Mean/std normalization (optional)

Normalization parameters must come from configuration.

---

## Denoising

Optional stage.

Supported methods:

- None
- Gaussian
- Bilateral

Must be configurable.

---

## Metadata Extraction

Return:

- Width
- Height
- Channels
- Bit depth
- File size
- Image format

Metadata should not alter inference.

---

# 8. Public Interfaces

```python
load_image(path: Path) -> np.ndarray

validate_image(image: np.ndarray) -> None

preprocess(path: Path) -> ProcessedImage

resize_image(image: np.ndarray) -> np.ndarray

normalize_image(image: np.ndarray) -> np.ndarray

extract_metadata(path: Path) -> ImageMetadata
```

---

# 9. Data Contracts

## ProcessedImage

Should contain:

- Original image
- RGB image
- Grayscale image
- Normalized image
- Metadata

Immutable after creation.

---

# 10. Error Handling

Handle:

- Missing files
- Corrupted images
- Unsupported formats
- Invalid dimensions
- Invalid channel counts

Never fail silently.

---

# 11. Configuration

Create/update:

```text
configs/app.yaml
```

Parameters:

- target_size
- interpolation
- normalization
- denoising
- supported_extensions

No hardcoded values.

---

# 12. Performance Targets

| Component | Target |
|-----------|-------:|
| Load | <3 ms |
| Validation | <1 ms |
| Resize | <2 ms |
| Color Conversion | <2 ms |
| Normalization | <1 ms |
| Total Pipeline | <10 ms |

CPU only.

---

# 13. Testing

Unit tests:

- Valid image
- Missing file
- Corrupted image
- Invalid dtype
- Invalid dimensions
- Resize correctness
- Color conversion
- Normalization

Integration tests:

- End-to-end preprocessing
- Deterministic output
- Metadata extraction

Performance test:

- Average latency over sample dataset

---

# 14. Acceptance Criteria

- All supported image formats load successfully.
- Invalid inputs raise descriptive errors.
- Preprocessing output is deterministic.
- Canonical image size is enforced.
- Tests pass.
- Benchmark meets target.
- Documentation updated.

---

# 15. Definition of Done

- [ ] Preprocessing package implemented
- [ ] Public interfaces documented
- [ ] Configuration integrated
- [ ] Logging integrated
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Benchmark completed
- [ ] Progress tracker updated

---

# 16. Deliverables

- Reusable preprocessing module
- Canonical `ProcessedImage` object
- Image validation framework
- Configuration-driven preprocessing pipeline
- Test suite
- Benchmark report

All downstream feature extraction modules must use this preprocessing pipeline as their only input source.
