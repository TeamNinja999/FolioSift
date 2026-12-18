# FolioSift 0.4.0 evaluation · 18 December 2026

Local runs on Windows, Python 3.11. The released package uses only the standard library. Competitors and scoring tools run in a separate environment.

| Collection | Pages | Precision | Recall | F1 | Role in development |
|---|---:|---:|---:|---:|---|
| [WCXB test](wcxb.json) | 511 | 90.94% | 90.23% | 88.60% | Test split used in v0.3.0 |
| [Zyte](independent.json) | 181 | 96.56% | 98.51% | 97.53% | Tuning |
| [Mozilla](independent.json) | 130 | 97.86% | 95.37% | 96.60% | Tuning |
| [CleanEval](clean.json) | 737 | 90.59% | 90.74% | 90.67% | Tuning |
| [Development snippets](results.json) | 1,018 | 94.92% | 95.97% | 95.44% | Training and tuning |

[Head-to-head results](../README.md#benchmarks) · [Previous report](https://github.com/TeamNinja999/FolioSift/tree/v0.3.0/benchmarks)

## WCXB test split

The [upstream evaluator](https://github.com/Murrough-Foley/web-content-extraction-benchmark/blob/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9/evaluate.py) counts overlapping lowercase words, including repetitions. It averages F1 across pages, so the headline F1 differs from the harmonic mean of the displayed precision and recall.

| Page type | Pages | FolioSift F1 | Best other local run | Other F1 |
|---|---:|---:|---|---:|
| Article | 257 | 95.33% | Trafilatura 2.4.0 recall | 96.01% |
| Collection | 34 | 71.09% | Trafilatura 2.4.0 | 63.67% |
| Documentation | 42 | 93.75% | Trafilatura 2.4.0 | 93.72% |
| Forum | 51 | 85.51% | Trafilatura 2.4.0 recall | 77.64% |
| Listing | 40 | 78.68% | Trafilatura 2.4.0 recall | 76.25% |
| Product | 28 | 75.76% | Trafilatura 2.4.0 recall | 73.93% |
| Service | 59 | 81.17% | Trafilatura 2.4.0 recall | 81.80% |

The [public comparison](PUBLIC.md) separates published results from these runs. The full local breakdown is in [wcxb.json](wcxb.json).

### Run the upstream evaluator directly

On 19 December 2026 the release wheel reproduced 0.9094 precision, 0.9023 recall and 0.8860 F1 on all 511 pages. Use Python 3.10+ in a clean environment from this checkout. Keep the prediction file local because it contains extracted text.

```sh
python -m pip install https://github.com/TeamNinja999/FolioSift/releases/download/v0.4.0/foliosift-0.4.0-py3-none-any.whl
git clone https://github.com/Murrough-Foley/web-content-extraction-benchmark .wcxb
git -C .wcxb checkout c039d5ee9f5a3a984a0e167e63aacd04e76e78a9
python benchmarks/wcxb_predictions.py .wcxb .wcxb/foliosift.json
python -X utf8 .wcxb/evaluate.py --split test --results .wcxb/foliosift.json --per-type
```

### Split audit

In v0.3.0 an initial prototype used the supplied development split. Before scoring WCXB we found 137 shared nonempty URLs and 139 distinct identical HTML documents across the two splits. We discarded the prototype weights. The [training filter](context_train.py) drops development pages with missing hostnames, overlapping test hostnames or matching SHA-256 hashes of decompressed HTML. It retained 1,310 of 1,497 development pages. The two layout models learned from 109,104 sampled blocks across those pages. The earlier prose model used 5,233 blocks from the separate snippet collection.

We used the split metadata and HTML to remove overlap. We knew v0.3.0 test results before developing v0.4.0. The new model and selection rules were fixed before this rerun. Related sites and near duplicates may remain. This is a self-run comparison on public data, without independent adjudication or significance tests.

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

## Webis evaluation

[All eight collections and archived competitors](PUBLIC.md#webis) use average per-page ROUGE-Lsum F1. We used whitespace tokens and NLTK sentence boundaries. The [scorer](webis.py) tracks longest common subsequences with integer bit operations and counts each matching reference position once per sentence, clipping matches to available words. Both sides empty scores one. We checked 1,000 random nonempty text pairs against rouge-score 0.1.2 with the Webis settings. Tokenizer versions may differ from historical runs.

Download the Git LFS files from [the pinned Webis archive](https://github.com/chatnoir-eu/web-content-extraction-benchmark/tree/36be6d9c4f96d3c613c21144c4d39e5d0cce93af) and supply their local paths.

```sh
python -m pip install nltk==3.10.4
python -m nltk.downloader punkt_tab
python -m benchmarks.webis combined.tar.xz metrics-computed.tar.xz
```

| Archive | SHA-256 |
|---|---|
| combined.tar.xz | ed4e57ecad343cdce51d06fa560c1f50965367ea6714cd08e85a439102bc4b1a |
| metrics-computed.tar.xz | c1c6c14994fb0e676c2371d46be672d5ba29f092f9678f5d63744c3ca7e075f5 |

## Retrain the structure classifier

Run this optional step in a disposable checkout. It overwrites `foliosift/structure.py`. We kept the [v0.3.0 prose and layout models](https://github.com/TeamNinja999/FolioSift/tree/v0.3.0/benchmarks) and used its parser for training before adding the visibility filter. The new classifier uses 161 features and 160 trees. NumPy supplies array operations. The training code builds logistic gradient-boosted decision trees with a fixed random seed. It reads raw HTML and human annotations directly.

```sh
python -m pip install numpy==2.4.6
git restore --source=v0.3.0 -- foliosift/blocks.py
python -m benchmarks.context_train .wcxb layout.npz
python -m benchmarks.boost layout.npz
git restore --source=v0.4.0 -- foliosift/blocks.py
python -S -m unittest discover -s tests
```

Third-party data and benchmark code remain under their respective terms. The release wheel contains only FolioSift code, learned parameters and packaging metadata.
