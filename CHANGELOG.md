# Release notes

## 0.2.0 · 18 December 2026

- Replaced the two-pass wrapper with a standalone HTML block parser, structural ranking and a compact classifier.
- Removed all runtime package dependencies. The Python API and command line stay the same.
- Added four evaluation collections, a reproducible training script and twelve regression tests.
- Preserved intentional repetitions within one container and handled articles nested inside forms.

[Results and limitations](benchmarks/README.md)

## 0.1.0 · 18 December 2026

Initial release using two Trafilatura passes. [Original implementation](https://github.com/TeamNinja999/FolioSift/tree/v0.1.0).
