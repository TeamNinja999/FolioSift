# Contributing

Use Python 3.10 or newer. Run `python -S -m unittest discover -s tests` in the project root. The `-S` flag keeps site packages off the import path.

For an extraction bug, share a minimal HTML snippet you have permission to publish, the expected text and the actual result. Remove personal information, tracking IDs and credentials.

For algorithm changes, add a regression test, record the dataset version and report precision and recall alongside F1. Label any datasets inspected during development. Reserve a fresh collection before claiming improvements on unseen pages.

The [benchmark guide](benchmarks/README.md) explains how to evaluate and retrain the classifier.
