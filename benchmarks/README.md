# Reproduce the extraction benchmark

From the FolioSift repository root in a fresh Python 3.11 environment, run

```sh
python -m pip install ".[benchmark]"
git clone https://github.com/adbar/trafilatura.git .corpus
git -C .corpus checkout a127766501e450eafaccfffdd8561ba577428d0c
python -m benchmarks.run .corpus
```

The runner imports the pinned [upstream evaluation helpers](https://github.com/adbar/trafilatura/blob/a127766501e450eafaccfffdd8561ba577428d0c/tests/eval_common.py). Every extractor sees the same archived pages. Trafilatura runs with comments off and tables on. Readability uses its HTML summary and Goose3 uses cleaned text, following upstream adapters. One Goose3 exception counted as an empty result.

The scorer checks for 2,979 desired and 2,810 unwanted substrings after normalization. It pools counts across pages before computing precision, recall, accuracy and F1 in that order. See [results.json](results.json) for the full confusion matrices.

We compared cutoffs from 30 to 500 characters and different fallback rules on this corpus during development. The release uses 200 characters and falls back to the precision output when longer. A separate unseen corpus is needed to measure generalization. This is a local comparison of the listed configurations only.
