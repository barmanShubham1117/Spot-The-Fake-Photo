# AI Workflow Rules

## Approach

Build this project using a **specification-first, incremental, and test-driven workflow**.

The project is intentionally designed around **modular handcrafted feature engineering**, where each feature module represents an independent computer vision subsystem. Development must always follow the project specifications before implementation.

All implementation decisions must originate from the project's context documents, including:

- `project-overview.md`
- `architecture.md`
- `feature-specification-framework.md`
- Chapter 2–10 Feature Specifications
- `progress-tracker.md`

The implementation process should always follow the pipeline:

```
Specification

↓

Architecture Review

↓

Module Design

↓

Implementation

↓

Unit Testing

↓

Integration Testing

↓

Benchmarking

↓

Documentation

↓

Feature Complete
```

Never implement functionality by assumption.

Every algorithm, feature, threshold, and interface must be traceable to the corresponding specification.

---

# Development Philosophy

The project follows four fundamental engineering principles.

## 1. Physics Before Machine Learning

Always prefer physically explainable computer vision techniques before introducing machine learning.

Machine learning is responsible for combining engineered features—not discovering them.

---

## 2. Explainability First

Every implemented feature must answer:

- What physical phenomenon does it measure?
- Why should it help distinguish screen recaptures?
- How does it influence the final prediction?

Avoid black-box implementations.

---

## 3. Modular Development

Every feature module must be independently:

- Developed
- Tested
- Benchmarked
- Visualized
- Documented

before integration.

---

## 4. Deterministic Behavior

The entire inference pipeline must remain deterministic.

Given identical input,

the output probability must always be identical.

---

# Scoping Rules

- Work on **one feature module at a time**.
- Implement **one feature** before moving to the next feature.
- Finish the entire implementation, testing, benchmarking, and documentation of the current feature before starting another.
- Never implement multiple feature categories simultaneously.
- Keep implementation units small enough to validate within minutes.
- Prefer complete vertical slices over partially implemented modules.
- Every feature should be independently executable and testable.
- Every implementation should preserve backward compatibility with previous modules.

---

# Recommended Development Order

The project should always be developed in the following order.

```
Project Infrastructure

↓

Preprocessing Pipeline

↓

Frequency Module

↓

Moiré Module

↓

Texture Module

↓

Edge Module

↓

Blur Module

↓

JPEG Module

↓

Photometric Module

↓

Reflection Module

↓

Rule Engine

↓

Feature Registry

↓

Logistic Regression

↓

Confidence Calibration

↓

predict.py

↓

Evaluation

↓

Optimization

↓

Documentation
```

This order minimizes dependencies and simplifies debugging.

---

# Feature Development Workflow

Every handcrafted feature follows the same lifecycle.

```
Read Specification

↓

Review Mathematical Definition

↓

Design Algorithm

↓

Implement

↓

Unit Test

↓

Visualize

↓

Benchmark

↓

Integrate

↓

Document

↓

Complete
```

No feature should skip any stage.

---

# When to Split Work

Split an implementation task if it combines:

- Multiple independent feature modules.
- Feature extraction and model training.
- Preprocessing and inference logic.
- Rule Engine and Logistic Regression implementation.
- Training pipeline and evaluation pipeline.
- Visualization and production inference.
- Benchmarking and feature extraction.
- Data collection and algorithm implementation.
- Multiple unrelated utility functions.
- Multiple feature specifications from different chapters.
- Any implementation that cannot be verified independently.

If a feature cannot be implemented, tested, and benchmarked in a single development cycle,

**the scope is too large and must be divided.**

---

# Implementation Priorities

Always prioritize implementation in this order:

1. Correctness
2. Explainability
3. Reproducibility
4. Maintainability
5. Performance
6. Optimization

Never sacrifice correctness for speed.

---

# Feature Implementation Rules

Each feature implementation must contain:

- Mathematical implementation
- Input validation
- Error handling
- Output normalization
- Benchmark hooks
- Visualization hooks
- Unit tests
- Documentation

No feature is considered complete without all of these components.

---

# Module Completion Criteria

A feature module is complete only when:

- Every feature specified in its chapter is implemented.
- All unit tests pass.
- Benchmark targets are met.
- Debug visualizations are available.
- Feature outputs are normalized.
- The module exposes a consistent interface.
- Documentation has been updated.

---

# Handling Missing Requirements

- Never invent computer vision algorithms not specified in the feature documents.
- Never invent normalization strategies.
- Never invent thresholds without documenting them.
- Never invent feature ordering.
- Never invent Logistic Regression inputs.

If ambiguity exists:

1. Resolve the ambiguity in the appropriate specification.
2. Update the documentation.
3. Continue implementation.

If a requirement is missing,

record it in

```
progress-tracker.md
```

under

```
Open Questions
```

before continuing.

---

# Protected Files

Do not modify the following unless explicitly instructed:

- `feature-specification-framework.md`
- `architecture.md`
- `project-overview.md`
- Completed chapter specifications
- Serialized model artifacts
- Feature registry
- Feature ordering
- Benchmark datasets
- Evaluation datasets

Generated documentation should never be modified directly during implementation.

---

# Feature Registry Rules

Every newly implemented feature must:

- Receive a unique Feature ID.
- Be registered in the Feature Registry.
- Define normalization.
- Define expected range.
- Define computational complexity.
- Define failure modes.
- Define unit tests.

Unregistered features must never enter the production pipeline.

---

# Rule Engine Rules

The Rule Engine must remain:

- Deterministic
- Explainable
- Modular
- Independent of machine learning

The Rule Engine must never:

- Learn parameters automatically.
- Depend on dataset labels.
- Access raw images directly.

It consumes only normalized handcrafted features.

---

# Logistic Regression Rules

The Logistic Regression module must:

- Consume only normalized handcrafted features.
- Never consume raw pixels.
- Preserve feature ordering.
- Store normalization parameters.
- Store model version information.
- Produce calibrated probabilities.

Feature order must never change after training.

---

# Confidence Calibration Rules

Confidence estimation must always consider:

- Rule Engine score
- Logistic Regression score
- Feature completeness
- Module failures
- Score disagreement

Confidence must never depend on arbitrary random values.

---

# Performance Rules

Every implementation should meet the following approximate targets.

| Component | Target |
|------------|---------|
| Image Loading | <1 ms |
| Preprocessing | <5 ms |
| Feature Module | <10 ms |
| Rule Engine | <1 ms |
| Logistic Regression | <1 ms |
| Score Fusion | <1 ms |
| Total Inference | <30 ms |

Optimize only after correctness is verified.

---

# Testing Rules

Every feature requires:

- Unit tests
- Edge-case tests
- Invalid input tests
- Performance tests
- Determinism tests
- Regression tests

Every module requires:

- Integration tests
- End-to-end inference tests

---

# Benchmark Rules

Benchmark each module independently.

Record:

- Mean latency
- Median latency
- Standard deviation
- Memory usage
- CPU utilization

Never optimize without benchmark evidence.

---

# Debugging Rules

Every module must support development visualizations.

Examples:

- FFT spectrum
- LBP histogram
- GLCM matrix
- Edge map
- Blur heatmap
- Reflection mask
- Feature importance chart

Visualization code must remain optional and disabled during production inference.

---

# Keeping Documentation in Sync

Whenever implementation changes:

Update the corresponding documentation:

- Architecture
- Feature Registry
- Feature Specifications
- Progress Tracker
- Benchmark Results
- Known Limitations
- Future Improvements

Documentation is considered part of the implementation.

---

# Code Review Checklist

Before merging any implementation:

- Matches specification
- Passes unit tests
- Passes integration tests
- Produces deterministic output
- Meets performance targets
- Has complete documentation
- Updates feature registry
- Updates benchmark results
- Preserves architecture invariants

---

# Before Moving to the Next Unit

Verify all of the following:

1. The current feature works end-to-end within its defined scope.
2. Every feature output is normalized correctly.
3. All unit tests pass.
4. Integration tests pass.
5. Benchmark targets are satisfied.
6. No invariant defined in `architecture.md` has been violated.
7. Feature Registry has been updated.
8. Documentation reflects the implementation.
9. `progress-tracker.md` reflects completed work.
10. The implementation remains deterministic.
11. The public interface remains unchanged.
12. The project builds and executes successfully.
13. No unfinished TODOs remain inside the completed feature.
14. The feature can be independently verified before beginning the next implementation unit.

Only after all of these conditions are satisfied should development proceed to the next feature or module.