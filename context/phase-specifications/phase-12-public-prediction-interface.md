# Phase 12 — Public Prediction Interface

> **Phase ID:** P12  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the **Public Prediction Interface** that exposes the complete inference pipeline through the assignment-required CLI.

This phase integrates:

- Image Preprocessing
- Unified Feature Engine
- Rule Engine
- Logistic Regression
- Decision Fusion

into a single, production-ready entry point.

---

# 2. Objectives

By the end of this phase:

- `predict.py` performs end-to-end inference.
- A single probability is returned for every valid image.
- The interface is deterministic, lightweight, and fast.
- Errors are handled gracefully.
- Latency can be measured for benchmarking.

---

# 3. Scope

## In Scope

- CLI interface
- Argument parsing
- Image loading
- Model loading
- End-to-end inference
- Error handling
- Logging
- Latency measurement
- Batch inference utility (optional)
- Unit, integration, and performance tests

## Out of Scope

- Model training
- Web UI
- Camera demo
- Dataset collection

---

# 4. Dependencies

Required:

- Phases 01–11 complete
- Serialized model artifacts
- Configuration system
- Logging framework

---

# 5. Directory Structure

```text
predict.py

src/
├── inference/
│   ├── __init__.py
│   ├── pipeline.py
│   ├── loader.py
│   ├── runtime.py
│   └── exceptions.py

scripts/
├── benchmark.py
└── batch_predict.py

tests/
└── inference/
```

---

# 6. Inference Pipeline

```text
Image Path
    ↓
Validation
    ↓
Preprocessing
    ↓
Unified Feature Engine
    ↓
Rule Engine
    ↓
Logistic Regression
    ↓
Decision Fusion
    ↓
Probability
    ↓
CLI Output
```

---

# 7. Responsibilities

The prediction interface shall:

- Accept a single image path.
- Validate input.
- Load all required configuration and model artifacts.
- Execute the complete inference pipeline.
- Print only the final probability to stdout.
- Return appropriate exit codes on failure.

---

# 8. Public Interface

Required command:

```bash
python predict.py image.jpg
```

Required output:

```text
0.93
```

Where:

- `0.0` = Real Photo
- `1.0` = Screen Recapture

No additional text should be printed in normal mode.

---

# 9. Runtime Behavior

Initialization:

1. Load configuration.
2. Initialize logging.
3. Load model.
4. Load scaler.
5. Load feature registry.

Per image:

1. Validate file.
2. Preprocess image.
3. Extract features.
4. Compute rule score.
5. Compute ML score.
6. Fuse scores.
7. Print probability.

---

# 10. Error Handling

Gracefully handle:

- Missing file
- Unsupported image
- Corrupted image
- Missing model
- Missing configuration
- Invalid feature vector

Errors should:

- Log details.
- Return non-zero exit code.
- Avoid Python stack traces in normal mode.

---

# 11. Configuration

Runtime behavior must be configuration-driven.

Suggested files:

```text
configs/
├── app.yaml
├── logging.yaml
├── fusion.yaml
└── thresholds.yaml
```

---

# 12. Logging

Support:

- INFO
- DEBUG
- ERROR

Debug mode may display:

- Latency
- Module timings
- Feature counts
- Confidence
- Rule score
- ML score

Normal mode prints only the probability.

---

# 13. Benchmarking

Provide benchmarking utility that records:

- Total inference latency
- Module-level latency
- Average latency over dataset
- Memory usage
- CPU utilization

Assignment metrics:

- Latency (ms/image)
- Device specification
- Approximate cost per image

---

# 14. Performance Targets

| Component | Target |
|-----------|-------:|
| Startup | <100 ms |
| Model Load | <50 ms |
| End-to-End Inference | <30 ms |
| CLI Overhead | <1 ms |

CPU only.

---

# 15. Testing

### Unit Tests

- CLI argument parsing
- Model loading
- Error handling
- Exit codes

### Integration Tests

- End-to-end inference
- Probability bounds
- Deterministic output

### Performance Tests

- Single-image latency
- Batch latency
- Memory usage

---

# 16. Acceptance Criteria

- `predict.py` executes successfully.
- Outputs a single probability.
- Complete inference pipeline integrated.
- Error handling implemented.
- Performance targets achieved.
- Tests pass.

---

# 17. Definition of Done

- [ ] CLI implemented
- [ ] Runtime pipeline implemented
- [ ] Configuration integrated
- [ ] Logging integrated
- [ ] Error handling complete
- [ ] Benchmark utility implemented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Progress tracker updated

---

# 18. Deliverables

- `predict.py`
- Runtime inference pipeline
- Benchmark utilities
- Batch prediction utility (optional)
- Automated test suite
- Benchmark report
- Assignment-ready prediction interface
