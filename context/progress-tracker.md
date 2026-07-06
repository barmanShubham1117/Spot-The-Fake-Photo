# Progress Tracker

Update this file after every meaningful implementation
change.

## Current Phase

- In progress

## Current Goal

- Build the core forensic pipeline and, if time permits, prototype a lightweight live demo that uses the camera and streams prediction results.

## Completed

- Initialized the repository structure for the project foundation phase.
- Added a Python packaging configuration with core dependencies.
- Implemented a configuration loader, logging utility, and feature registry skeleton.
- Added a CLI entry point at predict.py that runs successfully.
- Added pytest-based tests for the foundation layer.
- Implemented the preprocessing pipeline with validation, loading, orientation handling, resizing, color conversion, normalization, metadata extraction, and deterministic processing.
- Added preprocessing tests and configuration support for target size and normalization defaults.
- Implemented the frequency analysis module with FFT, power spectrum, periodicity, normalized feature vector output, and registry-compatible API.
- Implemented the moiré detection module with band-pass response, autocorrelation, wavelet energy, spectral peak analysis, normalization, feature vector output, registry integration, and a public moiré-score API.
- Implemented the texture analysis module with LBP, GLCM, entropy, local variance, texture uniformity, normalization, feature vector output, registry integration, and visualization helpers.

## In Progress

- The moiré and texture modules are implemented and verified with pytest.

## Next Up

- Optionally scaffold the live demo UI once the core inference path is stable.

## Open Questions

- Decide on the exact preprocessing defaults and image size policy for model training.
- Determine whether the frequency features should be refined further once real training data is available.

## Architecture Decisions

- Adopted a lightweight Python package structure with dedicated src/utils, src/features, configs, models, outputs, and logs directories to keep responsibilities separated.
- Chose a YAML-based configuration loader and a simple registry object so feature modules can be added incrementally without hard-coded wiring.
- Standardized preprocessing around a single ProcessedImage object that exposes the original image, RGB image, grayscale image, normalized image, and metadata.

## Session Notes

- The frequency module is complete and verified with pytest.
- The next implementation step should focus on the Moiré module.
