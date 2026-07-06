# Code Standards

## General

- Follow **SOLID**, **KISS**, **DRY**, and **YAGNI** principles throughout the project.
- Keep every module small, single-purpose, and independently testable.
- Every file should have one clear responsibility.
- Fix root causes rather than adding temporary workarounds.
- Never mix preprocessing, feature extraction, inference, and evaluation logic in the same module.
- Every feature implementation must be deterministic.
- Every algorithm must have a documented mathematical basis.
- Prioritize readability and maintainability over clever implementations.
- Avoid hidden side effects.
- Avoid duplicated implementations of algorithms.
- Every public function must have a clear contract.
- Use explicit naming instead of abbreviations whenever practical.
- Every implementation should follow the corresponding feature specification document.
- Never implement undocumented behavior.
- Keep functions short (preferably under 50 lines unless mathematically justified).
- Prefer composition over inheritance.
- Avoid premature optimization.
- Optimize only after benchmarking.
- Every optimization must preserve correctness.
- Every module should fail gracefully.
- Log useful diagnostics without exposing unnecessary internal details.

---

# Python

## General

- Target **Python 3.12+**
- Follow **PEP 8**.
- Follow **PEP 257** docstring conventions.
- Use type hints everywhere.
- Prefer immutable data whenever practical.
- Use dataclasses for structured objects.
- Avoid global mutable state.
- Prefer pathlib over os.path.
- Use context managers for file operations.
- Prefer vectorized NumPy operations over explicit Python loops.
- Avoid unnecessary memory copies.

---

## Type Hints

Required throughout the project.

Good

```python
def extract(image: np.ndarray) -> float:
```

Bad

```python
def extract(image):
```

Every public function should declare:

- parameter types
- return type

---

## Imports

Import order

```text
Standard Library

↓

Third-party Libraries

↓

Project Modules
```

Example

```python
from pathlib import Path

import cv2
import numpy as np

from src.features.frequency import fft
```

Avoid wildcard imports.

Never use

```python
from module import *
```

---

## Naming Conventions

### Variables

```python
gradient_magnitude
```

Never

```python
gm
```

unless mathematically standard.

---

### Functions

Use

```python
snake_case()
```

Example

```python
compute_fft()

normalize_feature()

extract_texture_features()
```

---

### Classes

Use

```python
PascalCase
```

Example

```python
FeatureExtractor

RuleEngine

LogisticRegressionModel
```

---

### Constants

Use

```python
UPPER_CASE
```

Example

```python
DEFAULT_IMAGE_SIZE

MAX_HIGHLIGHT_THRESHOLD
```

---

### Private Methods

Prefix

```python
_
```

Example

```python
_compute_fft()
```

---

# Computer Vision Standards

All image processing modules must:

- Accept NumPy arrays.
- Validate image dimensions.
- Validate image dtype.
- Handle grayscale and RGB safely.
- Avoid modifying the original image.
- Return deterministic outputs.

Preferred image format

```python
np.ndarray

dtype=np.uint8
```

or

```python
float32
```

depending on stage.

---

# Feature Extraction Standards

Every feature extractor must implement:

```python
extract()

normalize()

validate()
```

Every feature must produce

```python
FeatureResult
```

Example

```python
FeatureResult(
    id="FFT_001",
    value=0.84,
    normalized=0.79,
    confidence=0.94
)
```

---

# Rule Engine Standards

The Rule Engine must:

- Never access raw images.
- Consume only normalized features.
- Produce deterministic scores.
- Produce explainable evidence.
- Remain completely independent of machine learning.

---

# Machine Learning Standards

Only lightweight supervised learning is allowed.

Current model

```
Logistic Regression
```

Rules

- Never train on raw pixels.
- Never reorder features.
- Persist feature order.
- Persist normalization parameters.
- Persist model version.

---

# Error Handling

Never silently ignore errors.

Prefer

```python
raise ValueError(...)
```

instead of

```python
pass
```

Expected errors

- invalid image
- unsupported format
- missing model
- corrupted configuration

should produce descriptive messages.

---

# Logging

Use Python logging.

Never use

```python
print()
```

inside production code.

Log levels

```
DEBUG

INFO

WARNING

ERROR

CRITICAL
```

Debug visualizations should only appear in debug mode.

---

# Configuration

Never hardcode

- thresholds
- weights
- paths
- feature order

Configuration belongs in

```
configs/
```

Supported formats

```
yaml

json
```

---

# Testing

Every public module requires

- Unit tests
- Integration tests
- Performance tests

Every feature requires

- deterministic tests
- edge-case tests
- invalid input tests

---

# Performance

Avoid

- nested Python loops
- repeated FFT computation
- repeated image conversion

Prefer

- NumPy vectorization
- OpenCV optimized operators
- memory reuse

Benchmark before optimizing.

---

# Documentation

Every public class

must contain

```python
"""
Purpose

Parameters

Returns

Raises
"""
```

Complex algorithms should include

- mathematical intuition
- references
- assumptions

---

# API / CLI Interface

The public interface remains

```bash
python predict.py image.jpg
```

Output

```text
0.93
```

No additional console output during inference.

Debug output should require an explicit debug flag.

---

# Data and Storage

## Dataset

Lives in

```
data/
```

Contains

- real images
- screen images
- train split
- validation split
- test split

---

## Models

Lives in

```
models/
```

Contains

- Logistic Regression
- scaler
- feature registry
- normalization metadata
- feature order

---

## Configurations

Lives in

```
configs/
```

Contains

- thresholds
- module weights
- runtime settings
- normalization parameters

---

## Outputs

Lives in

```
outputs/
```

Contains

- evaluation reports
- benchmarks
- confusion matrices
- ROC plots
- debug images

---

## Logs

Lives in

```
logs/
```

Contains

- runtime logs
- benchmark logs
- error logs

---

# File Organization

## `src/preprocessing/`

Responsible for

- image loading
- validation
- resizing
- normalization
- color conversion

---

## `src/features/`

Responsible for

all handcrafted feature extraction.

Submodules

```
frequency/

moire/

texture/

edge/

blur/

jpeg/

photometric/

reflection/
```

---

## `src/rules/`

Responsible for

- Rule Engine
- evidence generation
- feature weighting
- explainability

---

## `src/models/`

Responsible for

- Logistic Regression
- training
- inference
- persistence
- calibration

---

## `src/fusion/`

Responsible for

- score fusion
- confidence estimation
- probability calculation

---

## `src/utils/`

Responsible for

- helper functions
- visualization
- shared math
- common utilities

---

## `tests/`

Contains

- unit tests
- integration tests
- regression tests
- benchmark tests

---

## `configs/`

Contains

all runtime configuration.

Never hardcode configurable values elsewhere.

---

## `models/`

Contains

serialized artifacts only.

No source code.

---

# Forbidden Practices

Never

- Duplicate feature implementations.
- Modify feature ordering after training.
- Hardcode normalization values in source code.
- Train on raw image pixels.
- Ignore exceptions.
- Mix feature extraction with inference.
- Mix benchmarking with production logic.
- Perform file I/O inside feature extraction functions.
- Mutate input images.
- Commit experimental code into production modules.
- Use random behavior during inference.

---

# Code Review Checklist

Every pull request must satisfy:

- Compiles successfully.
- Passes all unit tests.
- Passes integration tests.
- Deterministic outputs.
- Meets benchmark targets.
- Follows architecture.
- Matches specification.
- Includes documentation.
- Includes type hints.
- Includes logging.
- Includes tests.
- Preserves public interfaces.

---

# Definition of Done

A feature implementation is considered complete only if:

1. It matches the feature specification.
2. It passes all unit tests.
3. It passes integration tests.
4. It is benchmarked.
5. It is documented.
6. It follows architecture constraints.
7. It follows naming conventions.
8. It includes type hints.
9. It exposes a deterministic interface.
10. It is registered in the Feature Registry.
11. It integrates successfully with both the Rule Engine and the Logistic Regression pipeline.
12. It does not violate any invariant defined in `architecture.md`.