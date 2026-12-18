# FolioSift 0.2.0 evaluation · 18 December 2026

Local measurements on Windows with Python 3.11. The distribution has no runtime dependencies. Competitor packages are installed separately for comparison only.

| Collection | Pages | Precision | Recall | F1 | Use |
|---|---:|---:|---:|---:|---|
| [CleanEval](clean.json) | 737 | 90.70% | 87.72% | 89.19% | Held out |
| [Zyte](independent.json) | 181 | 93.96% | 98.04% | 95.95% | Rule refinement |
| [Mozilla](independent.json) | 130 | 95.79% | 93.97% | 94.87% | Rule refinement |
| [Development](results.json) | 1,018 | 94.62% | 95.60% | 95.11% | Training and tuning |

## Reading the results

- **CleanEval** uses every paired reference in [Web2Text's copy](https://github.com/dalab/web2text/tree/0f9c7b787ff125ce5190784e741c5b453ddf0560/src/main/resources/cleaneval). We stripped URL headers and paragraph, heading and list markers. The score uses Zyte's metric, so it may differ from other CleanEval reports.
- **Zyte** uses the [article extraction benchmark](https://github.com/scrapinghub/article-extraction-benchmark). We also rescored the archived predictions separately. Archived systems include results near 97% F1 and were not rerun. See the final section of [the JSON report](independent.json).
- **Mozilla** uses [Readability test fixtures](https://github.com/mozilla/readability/tree/ab4027a8b37669745016869a37a504727992b2ba/test/test-pages). We flattened expected HTML to plain text. This is a local comparison, not Mozilla's official test score.
- **Development** uses [human-labeled snippets](https://github.com/adbar/trafilatura/tree/a127766501e450eafaccfffdd8561ba577428d0c/tests) from the Trafilatura project. The classifier learned from 5,233 uniquely matched blocks. Its development score is in-sample. No competing extractor supplied model predictions or features.

The [first prototype](first-run.json) scored 95.32% on Zyte and 90.63% on Mozilla before we reviewed misses. The revised extractor handles pages inside forms, repeated prose and short fragments differently. CleanEval was reserved for the final comparison. No exact training URL matches were found in the CleanEval URL headers or Zyte records. This does not exclude shared sites or near duplicates.

For the first three collections, Zyte's scorer compares groups of four consecutive words, averages precision and recall across pages with defined denominators and computes their harmonic mean. Development scores pool desired and unwanted substring matches. The upstream development adapter scores Readability's HTML summary directly. The other collections use its plain text. Exceptions count as empty predictions and are listed in each JSON report. Reported differences are point estimates without significance tests.

## Reproduce

Use a separate Python 3.11 environment. Run these commands from the repository root. The pinned upstream repositories provide the datasets and evaluation code.

```sh
python -m pip install -r benchmarks/requirements.txt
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
python -m benchmarks.clean .zyte .clean
python -m benchmarks.independent .zyte .mozilla
python -m benchmarks.run .corpus
```

## Retrain the classifier

This optional step overwrites `foliosift/model.py`. NumPy supplies array operations. The training code builds logistic gradient-boosted decision trees with a fixed random seed. It reads raw HTML and human annotations directly.

```sh
python -m pip install numpy==2.4.6
python -m benchmarks.train .corpus
python -S -m unittest discover -s tests
```

Third-party data and benchmark code remain under their respective terms. The release wheel contains only FolioSift code, learned parameters and packaging metadata.
