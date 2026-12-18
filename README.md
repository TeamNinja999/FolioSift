![FolioSift — Web content extraction](assets/social.jpg)

<p align="center">
  <a href="https://github.com/TeamNinja999/FolioSift/releases/tag/v0.2.0"><img src="https://img.shields.io/badge/release-v0.2.0-6847db" alt="Release v0.2.0"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-2874b0" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/runtime_dependencies-0-008673" alt="Zero runtime dependencies">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-196e83" alt="MIT license"></a>
</p>

**Get the article text from a web page.** FolioSift reads static HTML, separates paragraphs from navigation and other page clutter, and returns plain text or JSON. Saved files stay on your machine.

[Install](#install) · [Python API](#python-api) · [Benchmarks](#benchmarks) · [How it works](#how-it-works) · [Release notes](CHANGELOG.md)

## Install

**1.** With Python 3.10 or newer, install the release.

```sh
python -m pip install https://github.com/TeamNinja999/FolioSift/releases/download/v0.2.0/foliosift-0.2.0-py3-none-any.whl
```

**2.** Read your first page.

```sh
python -m foliosift https://example.org
```

**3.** Save the result, or process a local file.

```sh
foliosift https://example.org -o article.txt
foliosift article.html --json -o article.json
```

If the shell cannot find `foliosift`, use `python -m foliosift`. Use `-` as the input to read HTML from stdin.

## Python API

```python
from foliosift import extract

page = """
<nav>Home | Sign in</nav>
<article>
  <p>The telescope recorded a new signal from the distant galaxy on Friday.</p>
  <p>The signal lasted several minutes before fading.</p>
</article>
<footer>Contact us</footer>
"""
print(extract(page))
```

**Output**

```text
The telescope recorded a new signal from the distant galaxy on Friday.
The signal lasted several minutes before fading.
```

Pass a string or bytes to `extract`. It returns a string and makes no network requests. Empty output means no main text was found.

## Benchmarks

**18 December 2026 · v0.2.0 · 2,066 pages across four collections**

F1 balances precision and recall. Compare scores within each column. The collections use different pages and the development set uses a different scoring method.

| Extractor | CleanEval | Zyte | Mozilla | Development |
| :--- | ---: | ---: | ---: | ---: |
| Pages | 737 | 181 | 130 | 1,018 |
| **FolioSift 0.2.0** | **89.19%** | 95.95% | 94.87% | **95.11%** |
| Readability-lxml 0.9 | 88.62% | 94.73% | **96.53%** | 87.83% |
| Trafilatura 2.4.0 · precision | 84.64% | **96.40%** | 93.04% | 92.74% |
| Trafilatura 2.4.0 · standard | 85.66% | 95.97% | 93.31% | 92.30% |
| Trafilatura 2.4.0 · recall | 85.99% | 95.91% | 93.35% | 91.63% |
| Goose3 3.1.22 | 81.16% | 89.64% | 80.98% | 82.38% |

**CleanEval was held out.** FolioSift had the highest F1 of these six configurations on that collection. We trained on development annotations and refined rules after inspecting the first Zyte and Mozilla runs. These local tests do not establish an overall ranking or a 98% F1 score.

[Methods and first-run scores](benchmarks/README.md) · [CleanEval data](benchmarks/clean.json) · [Zyte and Mozilla data](benchmarks/independent.json) · [Development data](benchmarks/results.json)

## How it works

1. [Parse HTML](foliosift/blocks.py) with Python's standard library and group visible text into blocks.
2. [Rank blocks](foliosift/rank.py) using shared containers, surrounding prose, punctuation and link density.
3. Score each block with [70 small decision trees](foliosift/model.py), then keep selected paragraphs in source order.

FolioSift's extraction and [training algorithms](benchmarks/train.py) are original to this project. The wheel includes the fitted trees. It requires no separate models, servers or extraction libraries.

**Limits** · The CLI fetches static HTML up to 10 MB. Supply rendered HTML for JavaScript-only pages. Very short pages, lists and unconventional layouts can confuse the classifier. Use trusted URLs and respect site access rules.

[Contribute](CONTRIBUTING.md) · [MIT license](LICENSE) · [Report a problem](https://github.com/TeamNinja999/FolioSift/issues)
