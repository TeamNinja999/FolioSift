# FolioSift 0.3.0 evaluation · 18 December 2026

Local runs on Windows, Python 3.11. The released package uses only the standard library. Competitors and scoring tools run in a separate environment.

| Collection | Pages | Precision | Recall | F1 | Role in development |
|---|---:|---:|---:|---:|---|
| [WCXB test](wcxb.json) | 511 | 91.29% | 86.41% | 86.61% | New test for this release |
| [Zyte](independent.json) | 181 | 95.21% | 98.36% | 96.76% | Tuning |
| [Mozilla](independent.json) | 130 | 96.09% | 93.77% | 94.92% | Tuning |
| [CleanEval](clean.json) | 737 | 90.54% | 89.59% | 90.06% | Tuning |
| [Development snippets](results.json) | 1,018 | 94.80% | 96.01% | 95.40% | Training and tuning |

[Head-to-head results](../README.md#benchmarks) · [Previous report](https://github.com/TeamNinja999/FolioSift/tree/v0.2.0/benchmarks)

## WCXB test split

The [upstream evaluator](https://github.com/Murrough-Foley/web-content-extraction-benchmark/blob/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9/evaluate.py) counts overlapping lowercase words, including repetitions. It averages F1 across pages, so the headline F1 differs from the harmonic mean of the displayed precision and recall.

| Page type | Pages | FolioSift F1 | Best other local run | Other F1 |
|---|---:|---:|---|---:|
| Article | 257 | 95.24% | Trafilatura recall | 96.01% |
| Collection | 34 | 59.34% | Trafilatura standard | 63.67% |
| Documentation | 42 | 92.45% | Trafilatura standard | 93.72% |
| Forum | 51 | **84.48%** | Trafilatura recall | 77.64% |
| Listing | 40 | 67.17% | Trafilatura recall | 76.25% |
| Product | 28 | **76.01%** | Trafilatura recall | 73.93% |
| Service | 59 | 80.68% | Trafilatura recall | 81.80% |

The v0.2.0 wheel scored 84.98% with the same word metric. The full set of v0.3.0 and competitor results is in [wcxb.json](wcxb.json). WCXB also [reports 89.3% for rs-trafilatura](https://github.com/Murrough-Foley/web-content-extraction-benchmark/tree/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9#held-out-test-set-511-pages). We could not install a compatible binary for that package here. That published result is separate from our runs.

### Split audit

An initial prototype used the supplied development split. Before scoring WCXB we found 137 shared nonempty URLs and 139 distinct identical HTML documents across the two splits. We discarded the prototype weights. The [training filter](context_train.py) drops development pages with missing hostnames, overlapping test hostnames or matching SHA-256 hashes of decompressed HTML. It retained 1,310 of 1,497 development pages. The release layout model learned from 109,104 sampled blocks across those pages. The earlier prose model used 5,233 blocks from the separate snippet collection.

We used the split metadata and HTML to remove overlap. Test scores were first computed after the final model and rules were fixed. Related sites and near duplicates may remain. This is a self-run comparison on public data, without independent adjudication or significance tests.

## Other collections

- [Zyte](https://github.com/scrapinghub/article-extraction-benchmark) supplies the article text and the four-word sequence scorer. We separately rescored its archived predictions, which include systems near 97% F1. See the last section of [independent.json](independent.json).
- [Mozilla](https://github.com/mozilla/readability/tree/ab4027a8b37669745016869a37a504727992b2ba/test/test-pages) provides HTML fixtures. We converted expected pages to plain text.
- [CleanEval](https://github.com/dalab/web2text/tree/0f9c7b787ff125ce5190784e741c5b453ddf0560/src/main/resources/cleaneval) includes 737 paired references. We removed URL headers and structural markers. This collection was held out in v0.2.0 and used for tuning in v0.3.0.
- [Development snippets](https://github.com/adbar/trafilatura/tree/a127766501e450eafaccfffdd8561ba577428d0c/tests) use pooled desired and unwanted substring matches. This is an in-sample result.

Zyte, Mozilla and CleanEval use Zyte's four-word scorer, which combines mean precision and recall. Benchmark exceptions count as empty predictions. The raw files include error counts. The snippet adapter uses Readability's HTML summary directly. The other collections use its text. [First-run data](first-run.json) is historical v0.2.0 data.

[Data credits and licensing](../NOTICE.md)

## Reproduce

Use a separate Python 3.11 environment. Run these commands from the repository root. The pinned upstream repositories provide the datasets and evaluation code.

```sh
python -m pip install -r benchmarks/requirements.txt
git clone https://github.com/Murrough-Foley/web-content-extraction-benchmark .wcxb
git -C .wcxb checkout c039d5ee9f5a3a984a0e167e63aacd04e76e78a9
git clone https://github.com/scrapinghub/article-extraction-benchmark .zyte
git -C .zyte checkout 4a3bc979f76c0df73cb95fe272e2fc1b96f9f010
git clone https://github.com/mozilla/readability .mozilla
git -C .mozilla checkout ab4027a8b37669745016869a37a504727992b2ba
git clone https://github.com/dalab/web2text .clean
git -C .clean checkout 0f9c7b787ff125ce5190784e741c5b453ddf0560
git clone https://github.com/adbar/trafilatura .corpus
git -C .corpus checkout a127766501e450eafaccfffdd8561ba577428d0c
```

Each command below prints JSON. Development score arrays contain precision, recall, accuracy and F1 in that order.

```sh
python -X utf8 -m benchmarks.wcxb .wcxb
python -m benchmarks.clean .zyte .clean
python -m benchmarks.independent .zyte .mozilla
python -m benchmarks.run .corpus
```

## Retrain the classifier

This optional step overwrites `foliosift/model.py` and `foliosift/layout.py`. NumPy supplies array operations. The training code builds logistic gradient-boosted decision trees with a fixed random seed. It reads raw HTML and human annotations directly.

```sh
python -m pip install numpy==2.4.6
python -m benchmarks.train .corpus
python -m benchmarks.context_train .wcxb layout.npz
python -m benchmarks.boost layout.npz
python -S -m unittest discover -s tests
```

Third-party data and benchmark code remain under their respective terms. The release wheel contains only FolioSift code, learned parameters and packaging metadata.
