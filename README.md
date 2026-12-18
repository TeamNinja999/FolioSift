![FolioSift — Web content extraction](assets/social.jpg)

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-19cba5"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-3776ab">
  <a href="#benchmark"><img alt="Development F1 93.19%" src="https://img.shields.io/badge/development_F1-93.19%25-006b61"></a>
</p>

**Turn a web page into readable article text.** Feed FolioSift a URL, saved HTML or a pipe. Get UTF-8 text for reading or JSON for your next processing step. Local files stay on your machine.

[Install](#install) · [Python API](#python-api) · [Benchmark](#benchmark) · [Reproduce the results](benchmarks/README.md)

## Install

With Python 3.10 or newer, run

```sh
python -m pip install https://github.com/TeamNinja999/FolioSift/releases/download/v0.1.0/foliosift-0.1.0-py3-none-any.whl
```

## Extract your first page

```sh
foliosift https://example.org
```

| Task | Command |
| --- | --- |
| Save an article | `foliosift article.html -o article.txt` |
| Export JSON | `foliosift article.html --json -o article.json` |
| Read a pipe | `curl -sL https://example.org \| foliosift -` |
| Run without a PATH entry | `python -m foliosift article.html` |

## Python API

```python
from foliosift import extract

html = """
<nav>Account settings</nav>
<article>
  <p>The telescope recorded a new signal from the distant galaxy on Friday.</p>
  <p>The signal lasted several minutes before fading.</p>
</article>
"""
print(extract(html))
```

```text
The telescope recorded a new signal from the distant galaxy on Friday.
The signal lasted several minutes before fading.
```

`extract` accepts HTML as a string or bytes and returns a string. Empty output means no article was detected. For JavaScript-heavy sites, supply rendered HTML. The CLI fetches static pages up to 10 MB. Use trusted URLs and respect site access rules.

## Benchmark

**1,018 pages · 5,789 labeled segments · Python 3.11 · Windows**

| Extractor | Precision | Recall | Accuracy | F1 |
| :--- | ---: | ---: | ---: | ---: |
| **FolioSift 0.1.0** | 92.21% | 94.19% | **92.92%** | **93.19%** |
| Trafilatura 2.4.0 · precision | 92.18% | 93.32% | 92.49% | 92.74% |
| Trafilatura 2.4.0 · standard | 89.10% | **95.74%** | 91.78% | 92.30% |
| Trafilatura 2.4.0 · recall | 87.86% | **95.74%** | 91.00% | 91.63% |
| readability-lxml 0.9 | 87.84% | 87.81% | 87.48% | 87.83% |
| Goose3 3.1.22 | **94.17%** | 73.21% | 83.88% | 82.38% |

FolioSift recovered 26 more labeled article segments than Trafilatura's precision mode and kept one additional unwanted segment. **Development results only.** We chose the filtering threshold on this same corpus. Performance on unseen sites remains unverified.

[Raw scores and error counts](benchmarks/results.json) · [Scoring and reproduction](benchmarks/README.md)

## How it works

FolioSift runs [Trafilatura](https://github.com/adbar/trafilatura) twice. It keeps lines supported by the precision pass and recovers long paragraphs from the standard pass. If this yields less text than the precision pass, it uses that pass instead. A final filter removes common short sharing and subscription prompts.

Two passes cost extra processing time. Short captions, headings and lists can be missed. The benchmark measures labeled snippets and does not check ordering or duplication.

## Contributing

Run `python -m unittest discover -s tests` after installing the package from a checkout with `python -m pip install -e .`. Include a short, shareable HTML fixture with extraction fixes. Reports of failures on new sites are especially helpful.

[MIT license](LICENSE) · Built on Trafilatura, licensed under Apache 2.0.
