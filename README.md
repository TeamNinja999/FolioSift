![FolioSift v0.4.0 — Web content extraction in pure Python](assets/social.png)

FolioSift turns static web pages into readable text. Give it a URL, saved HTML or a pipe. Get plain text or JSON back. The extractor runs locally with Python's standard library and **zero runtime dependencies**.

**[Try the live demo](https://teamninja999.github.io/FolioSift/)** · [Open in Colab](https://colab.research.google.com/github/TeamNinja999/FolioSift/blob/main/examples/quickstart.ipynb) · [Install](#install) · [Python API](#python-api) · [Benchmarks](#benchmarks) · [Release notes](CHANGELOG.md) · [MIT license](LICENSE)

## Install

**1. Install from [PyPI](https://pypi.org/project/foliosift/)** with Python 3.10 or later.

```sh
python -m pip install foliosift
```

**2. Read a page.**

```sh
python -m foliosift https://example.org
```

**3. Save the result.**

```sh
python -m foliosift https://example.org -o article.txt
```

| Task | Command |
|---|---|
| Read a saved page | `foliosift article.html` |
| Export JSON | `foliosift article.html --json -o article.json` |
| Read HTML from stdin | `foliosift -` |
| Check your version | `foliosift --version` |

If your shell cannot find `foliosift`, use `python -m foliosift`.

## Python API

```python
from foliosift import extract

html = """
<nav>Home | Sign in</nav>
<article>
  <p>The telescope recorded a new signal from the distant galaxy on Friday.</p>
  <p>The signal lasted several minutes before fading.</p>
</article>
<footer>Contact us</footer>
"""
print(extract(html))
```

```text
The telescope recorded a new signal from the distant galaxy on Friday.
The signal lasted several minutes before fading.
```

`extract` accepts HTML as a string or bytes and returns a string. It makes no network requests. An empty string means the extractor found no main text.

## Benchmarks

[![WCXB test F1 on 511 pages. FolioSift 88.60%, rs-trafilatura 89.3%, Trafilatura recall 87.42%.](assets/wcxb.png)](benchmarks/PUBLIC.md#wcxb)

**18 December 2026 · F1 scores · 2,577 pages**

Scores are comparable within each column. WCXB uses word overlap, three collections use four-word sequences, and the development set uses labeled snippets.

| Extractor | WCXB | Zyte | Mozilla | CleanEval | Development |
|:---|---:|---:|---:|---:|---:|
| Pages | 511 | 181 | 130 | 737 | 1,018 |
| **FolioSift 0.4.0** | **88.60%** | **97.53%** | **96.60%** | **90.67%** | **95.44%** |
| FolioSift 0.3.0 | 86.61% | 96.76% | 94.92% | 90.06% | 95.40% |
| FolioSift 0.2.0 | 84.98% | 95.95% | 94.87% | 89.19% | 95.11% |
| Trafilatura 2.4.0 | 86.79% | 95.97% | 93.31% | 85.66% | 92.30% |
| Trafilatura · recall | 87.42% | 95.91% | 93.35% | 85.99% | 91.63% |
| Trafilatura · precision | 80.65% | 96.40% | 93.04% | 84.64% | 92.74% |
| Readability-lxml 0.9 | 75.86% | 94.73% | 96.53% | 88.62% | 87.83% |
| Goose3 3.1.22 | 66.10% | 89.64% | 80.98% | 81.16% | 82.31% |

FolioSift led these local runs. Its largest WCXB gains came on collections (59.34% to 71.09%) and listings (67.17% to 78.68%). Product pages slipped from 76.01% to 75.76%. The Mozilla lead is only 0.07 percentage points. No significance tests were run.

**The 98% target remains open.** WCXB [reports 89.3%](https://github.com/Murrough-Foley/web-content-extraction-benchmark/tree/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9#held-out-test-set-511-pages) for rs-trafilatura on the test split. We knew earlier WCXB results and used the other four collections during development. The archived Zyte AutoExtract and Diffbot predictions date to November 2019. Current commercial performance is unknown.

[Public scores and eight Webis collections](benchmarks/PUBLIC.md) · [Method and reproduction steps](benchmarks/README.md) · [WCXB page types](benchmarks/wcxb.json)

## How it works

1. [Parse the HTML](foliosift/blocks.py) into visible blocks, retaining their order, ancestry and link density.
2. [Score the surrounding layout](foliosift/context.py) using headings, neighboring blocks and [repeated layouts](foliosift/regions.py).
3. [Select the main text](foliosift/selection.py) with different rules for prose and structured content.

The extraction logic, tree training code and inference engine are original to FolioSift. All three fitted models ship in the wheel. NumPy is only needed to retrain them.

**Limits** · Static HTML only. Supply rendered HTML for JavaScript-driven pages. Listings and collections remain harder than articles. The CLI accepts remote pages up to 10 MB. Use trusted URLs and respect site access rules.

[Contributing](CONTRIBUTING.md) · [Report an issue](https://github.com/TeamNinja999/FolioSift/issues) · [Logo](assets/logo.svg) · [Credits](NOTICE.md)
