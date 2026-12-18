# Data and model credits

FolioSift source code is released under the [MIT license](LICENSE).

The layout classifiers in `foliosift/layout.py` and `foliosift/structure.py` contain decision tree parameters learned from a filtered subset of [WCXB v1.0](https://github.com/Murrough-Foley/web-content-extraction-benchmark/tree/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9), copyright © 2026 Murrough Foley, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). FolioSift converts page annotations to block labels, filters overlaps, extracts numerical features and fits its own trees. No source pages or reference text are distributed.

The first-stage classifier in `foliosift/model.py` was fitted using annotated examples from [Trafilatura's evaluation corpus](https://github.com/adbar/trafilatura/tree/a127766501e450eafaccfffdd8561ba577428d0c/tests), maintained by Adrien Barbaresi and contributors. FolioSift uses its own code for feature extraction, training and inference.

Third-party datasets, test scripts and comparison packages retain their respective terms. Their authors have not endorsed this release.

Aggregate benchmark results and their sources appear in [the comparison](benchmarks/PUBLIC.md).
