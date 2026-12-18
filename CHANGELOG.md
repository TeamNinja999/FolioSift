# Release notes

## 0.4.0 · 18 December 2026

- Added a third classifier for recurring page structures, text position and section boundaries.
- Improved selection on catalogs and multi-article pages. Skip inline hidden text and reduce duplicated paragraphs across containers.
- Raised WCXB test F1 from 86.61% to 88.60% and Mozilla F1 from 94.92% to 96.60%.
- Added [public scores](benchmarks/PUBLIC.md) and eight Webis evaluations. Installation and the Python API are unchanged.

## 0.3.0 · 18 December 2026

- Added a layout classifier using 100 features and 115 decision trees alongside the original prose model.
- Added a direct WCXB comparison and a training filter for overlapping hostnames and HTML.
- Improved F1 over 0.2.0 on all five collections. The largest gain was 1.64 percentage points on WCXB.
- Added `foliosift --version`, five regression tests, a new logo and a versioned social preview.

[Benchmark report](benchmarks/README.md)

## 0.2.0 · 18 December 2026

- Replaced the two-pass wrapper with a standalone HTML block parser, structural ranking and a compact classifier.
- Removed all runtime package dependencies. The Python API and command line stay the same.
- Added four evaluation collections, a reproducible training script and twelve regression tests.
- Preserved intentional repetitions within one container and handled articles nested inside forms.

[Results and limitations](https://github.com/TeamNinja999/FolioSift/blob/v0.2.0/benchmarks/README.md)

## 0.1.0 · 18 December 2026

Initial release using two Trafilatura passes. [Original implementation](https://github.com/TeamNinja999/FolioSift/tree/v0.1.0).
