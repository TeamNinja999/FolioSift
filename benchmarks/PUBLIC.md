# Public benchmark results · 18 December 2026

Compare within a dataset and scoring method. We evaluated FolioSift locally. Archived results reflect the systems available to the original authors. This report covers the public releases linked below. Services without a published score on the same fixtures remain unranked.

[Local runs](../README.md#benchmarks) · [WCXB](#wcxb) · [Zyte](#zyte) · [Webis](#webis) · [Reproduction](README.md)

## WCXB

The [WCXB repository](https://github.com/Murrough-Foley/web-content-extraction-benchmark/tree/c039d5ee9f5a3a984a0e167e63aacd04e76e78a9) publishes four scores on the 511-page test split. FolioSift trails the best published score by 0.70 percentage points. See [all local test runs](wcxb.json).

| System | Test F1 | Source |
|---|---:|---|
| rs-trafilatura | 89.3% | WCXB |
| FolioSift 0.4.0 | 88.60% | Local |
| Trafilatura | 83.3% | WCXB |
| dom-smoothie | 80.8% | WCXB |
| Readability | 72.6% | WCXB |

### Development split

The [April 2026 leaderboard](https://webcontentextraction.org/) uses 1,497 development pages. FolioSift learned from a filtered subset. Its test result belongs in the table above.

| System | F1 | Precision | Recall |
|---|---:|---:|---:|
| rs-trafilatura | 85.9% | 86.3% | 89.0% |
| MinerU-HTML (0.6B) | 82.7% | 84.5% | 84.0% |
| Resiliparse | 79.7% | 78.3% | 86.3% |
| Trafilatura | 79.1% | 85.2% | 79.3% |
| dom-smoothie | 76.2% | 80.6% | 76.8% |
| ReaderLM-v2 (1.5B) | 74.1% | 74.1% | 79.0% |
| dom-content-extraction | 73.1% | 75.7% | 78.9% |
| Newspaper4k | 72.0% | 83.8% | 68.3% |
| magic-html | 71.9% | 81.3% | 71.3% |
| jusText | 70.7% | 77.1% | 69.5% |
| BoilerPy3 | 68.7% | 79.5% | 66.1% |
| Readability | 67.4% | 68.4% | 71.2% |
| Goose3 | 65.1% | 84.5% | 59.3% |

The GitHub snapshot instead reports Readability at 67.5% F1, 68.5% precision and 71.3% recall, and Goose3 at 65.2% F1. Its development breakdown follows.

| Page type | rs-trafilatura | MinerU | Trafilatura | dom-smoothie | Readability |
|---|---:|---:|---:|---:|---:|
| Article | 93.2% | 92.8% | 92.6% | 90.8% | 82.5% |
| Documentation | 93.2% | 83.8% | 88.8% | 86.8% | 73.6% |
| Service | 84.4% | 82.4% | 76.3% | 71.4% | 60.4% |
| Forum | 80.8% | 79.4% | 58.5% | 53.0% | 46.6% |
| Collection | 71.6% | 50.6% | 55.3% | 50.4% | 44.5% |
| Listing | 70.7% | 71.0% | 58.9% | 59.6% | 49.6% |
| Product | 64.1% | 61.9% | 56.7% | 50.2% | 40.7% |

## Zyte

We rescored all 34 sets of predictions in the [Zyte article benchmark](https://github.com/scrapinghub/article-extraction-benchmark/tree/4a3bc979f76c0df73cb95fe272e2fc1b96f9f010) on 181 articles. FolioSift used this collection for tuning. The precision and recall columns use the same four-word scorer. [Raw scores](independent.json)

**Commercial coverage** · FolioSift scored 0.52 points above AutoExtract and 2.43 above Diffbot on these archived submissions. Both services were evaluated in November 2019. We found no comparable current commercial results for WCXB or the 130 Mozilla fixtures and made no paid API calls. The [Mozilla results](../README.md#benchmarks) use our own conversion of fixtures to text.

| System | Version or date | F1 | Precision | Recall |
|---|---|---:|---:|---:|
| FolioSift | 0.4.0 local | 97.526% | 96.561% | 98.510% |
| AutoExtract | Nov 2019 | 97.002% | 98.449% | 95.597% |
| rs_trafilatura | 9261e08 | 96.995% | 95.101% | 98.966% |
| go_trafilatura | ae7ea06 | 95.968% | 94.030% | 97.988% |
| trafilatura | 2.0.0 | 95.750% | 93.829% | 97.752% |
| Diffbot | Nov 2019 | 95.092% | 95.812% | 94.383% |
| newspaper | — | 94.866% | 96.388% | 93.392% |
| news_please | — | 94.815% | 96.365% | 93.314% |
| readability_js | 0.6.0 | 94.675% | 91.394% | 98.199% |
| go_readability_fork | fb0fbc5 | 94.674% | 91.395% | 98.196% |
| go_readability | 9f5bf5c | 93.411% | 89.997% | 97.096% |
| go_domdistiller | 25b8d04 | 92.743% | 90.079% | 95.569% |
| readability | 0.8.4.1 | 92.228% | 91.329% | 93.145% |
| dragnet | — | 90.676% | 92.514% | 88.910% |
| goose3 | 3.1.20 | 89.642% | 94.028% | 85.647% |
| readable_readability | 0.4.0 | 88.388% | 88.644% | 88.133% |
| readability_rs | 0.3.0 | 87.306% | 90.562% | 84.276% |
| dom_smoothie | 0.14.0 | 86.462% | 78.474% | 96.261% |
| boilerpipe | — | 85.964% | 84.975% | 86.976% |
| readabilityrs | 0.1.2 | 83.236% | 74.522% | 94.258% |
| llm_readability | 0.0.13 | 82.900% | 85.052% | 80.854% |
| justext | 3.0.2 | 80.383% | 85.820% | 75.594% |
| boilerpipe_rs | 0.6.0 | 73.863% | 76.136% | 71.721% |
| inscriptis | 2.6.0 | 67.944% | 51.653% | 99.245% |
| html-text | 0.7.0 | 66.494% | 49.951% | 99.420% |
| beautifulsoup | 4.13.5 | 66.492% | 49.950% | 99.417% |
| html2text | 2025.4.15 | 66.156% | 49.862% | 98.268% |
| fast_html2md | 0.0.58 | 51.474% | 35.066% | 96.740% |
| august | 2.4.0 | 47.070% | 31.232% | 95.497% |
| nanohtml2text | 0.2.1 | 46.856% | 30.861% | 97.270% |
| html2text_rs | 0.16.7 | 43.792% | 28.320% | 96.525% |
| mdka | 1.6.5 | 43.479% | 28.522% | 91.412% |
| xpath-text | 5.4.0 | 39.416% | 24.595% | 99.192% |
| htmd | 0.5.0 | 18.441% | 10.190% | 96.970% |
| html2md_rs | 0.10.2 | 15.024% | 14.159% | 16.003% |

### Upstream reports

The original tables include older versions. Here are their published point estimates in percent. Accuracy measures exact agreement under the upstream scorer. Follow the [source](https://github.com/scrapinghub/article-extraction-benchmark/tree/4a3bc979f76c0df73cb95fe272e2fc1b96f9f010) for uncertainty estimates.

| Group | System | Version | F1 | Precision | Recall | Accuracy |
|---|---|---|---:|---:|---:|---:|
| Latest | august | 2.4.0 | 47.1% | 31.2% | 95.5% | 0.0% |
| Latest | beautifulsoup | 4.13.5 | 66.5% | 49.9% | 99.4% | 0.0% |
| Latest | boilerpipe_rs | 0.6.0 | 73.9% | 76.1% | 71.7% | 0.0% |
| Latest | dom_smoothie | 0.14.0 | 86.5% | 78.5% | 96.3% | 5.5% |
| Latest | fast_html2md | 0.0.58 | 51.5% | 35.1% | 96.7% | 0.0% |
| Latest | go_domdistiller | 25b8d04 | 92.7% | 90.1% | 95.6% | 6.1% |
| Latest | go_readability | 9f5bf5c | 93.4% | 90.0% | 97.1% | 18.8% |
| Latest | go_readability_fork | fb0fbc5 | 94.7% | 91.4% | 98.2% | 16.6% |
| Latest | go_trafilatura | ae7ea06 | 96.0% | 94.0% | 98.0% | 28.7% |
| Latest | goose3 | 3.1.20 | 89.6% | 94.0% | 85.6% | 23.2% |
| Latest | htmd | 0.5.0 | 18.4% | 10.2% | 97.0% | 0.0% |
| Latest | html-text | 0.7.0 | 66.5% | 50.0% | 99.4% | 0.0% |
| Latest | html2md_rs | 0.10.2 | 15.0% | 14.2% | 16.0% | 0.0% |
| Latest | html2text | 2025.4.15 | 66.2% | 49.9% | 98.3% | 0.0% |
| Latest | html2text_rs | 0.16.7 | 43.8% | 28.3% | 96.5% | 0.0% |
| Latest | inscriptis | 2.6.0 | 67.9% | 51.7% | 99.2% | 0.0% |
| Latest | justext | 3.0.2 | 80.4% | 85.8% | 75.6% | 8.8% |
| Latest | llm_readability | 0.0.13 | 82.9% | 85.1% | 80.9% | 7.7% |
| Latest | mdka | 1.6.5 | 43.5% | 28.5% | 91.4% | 0.0% |
| Latest | nanohtml2text | 0.2.1 | 46.9% | 30.9% | 97.3% | 0.0% |
| Latest | readability | 0.8.4.1 | 92.2% | 91.3% | 93.1% | 31.5% |
| Latest | readability_js | 0.6.0 | 94.7% | 91.4% | 98.2% | 16.6% |
| Latest | readability_rs | 0.3.0 | 87.3% | 90.6% | 84.3% | 22.7% |
| Latest | readabilityrs | 0.1.2 | 83.2% | 74.5% | 94.3% | 2.8% |
| Latest | readable_readability | 0.4.0 | 88.4% | 88.6% | 88.1% | 17.7% |
| Latest | rs_trafilatura | 9261e08 | 97.0% | 95.1% | 99.0% | 28.7% |
| Latest | trafilatura | 2.0.0 | 95.8% | 93.8% | 97.8% | 29.3% |
| Latest | xpath-text | 5.4.0 | 39.4% | 24.6% | 99.2% | 0.0% |
| Previous | newspaper4k | 0.9.3.1 | 94.9% | 96.4% | 93.4% | 32.6% |
| Previous | news_please | 1.6.16 | 94.8% | 96.4% | 93.3% | 32.6% |
| Previous | readability-lxml | 0.8.4.1 | 92.2% | 91.3% | 93.1% | 31.5% |
| Nov 2019 | AutoExtract | Nov 2019 | 97.0% | 98.4% | 95.6% | 47.0% |
| Nov 2019 | Diffbot | Nov 2019 | 95.1% | 95.8% | 94.4% | 34.8% |
| Nov 2019 | boilerpipe | ab3694d | 86.0% | 85.0% | 87.0% | 0.6% |
| Nov 2019 | dragnet | 1b65e7b | 90.7% | 92.5% | 88.9% | 22.1% |
| Nov 2019 | html-text | 0.5.1 | 66.5% | 50.0% | 99.4% | 0.0% |
| Nov 2019 | newspaper3k | 0.2.8 | 91.2% | 91.7% | 90.6% | 26.0% |
| Nov 2019 | readability-lxml | 0.7.1 | 92.2% | 91.3% | 93.1% | 31.5% |
| Nov 2019 | xpath-text | 4.4.2 | 39.4% | 24.6% | 99.2% | 0.0% |
| Apr 2021 | trafilatura | 0.5.1 | 94.5% | 92.5% | 96.6% | 22.1% |
| Apr 2021 | go_readability | bdc8717 | 94.3% | 91.2% | 97.5% | 21.0% |
| Apr 2021 | readability_js | Feb 2021 | 88.7% | 85.3% | 92.4% | 14.9% |
| Apr 2021 | go_domdistiller | 1c90a88 | 92.7% | 90.1% | 95.6% | 6.6% |
| Apr 2021 | news_please | 1.5.17 | 91.1% | 91.7% | 90.6% | 24.9% |
| Apr 2021 | goose3 | 3.1.8 | 88.7% | 93.0% | 84.7% | 22.7% |
| Apr 2021 | inscriptis | 1.1.2 | 67.9% | 51.7% | 99.3% | 0.0% |
| Apr 2021 | html2text | 2020.1.16 | 66.2% | 49.9% | 98.3% | 0.0% |
| Apr 2021 | justext | 2.2.0 | 80.2% | 85.8% | 75.4% | 8.8% |
| Apr 2021 | beautifulsoup | 4.9.3 | 66.5% | 49.9% | 99.4% | 0.0% |

## Webis

We ran the frozen extractor on 3,985 pages from the [Webis combined archive](https://github.com/chatnoir-eu/web-content-extraction-benchmark/tree/36be6d9c4f96d3c613c21144c4d39e5d0cce93af). The other 22 rows summarize its archived page scores. Bold indicates the highest mean ROUGE-Lsum F1 per column. [All scores and counts](webis.json) · [Scoring method](README.md#webis-evaluation)

CETD, CleanPortalEval, Dragnet, Google Trends 2017 and L3S-GN1 were new evaluations for this release. We did not audit cross-corpus duplicates. The remaining three collections overlap with development data. Their page counts or metrics differ from the local four-word runs.

| System | cetd (700) | cleanportaleval (71) | dragnet (1379) | google-trends-2017 (180) | l3s-gn1 (621) |
|---|---:|---:|---:|---:|---:|
| FolioSift 0.4.0 | 91.37% | **93.59%** | 81.78% | **83.15%** | 92.09% |
| boilernet | 81.73% | 75.12% | 70.30% | 80.05% | 79.44% |
| boilerpipe | 84.97% | 90.89% | 77.31% | 70.36% | **95.06%** |
| bs4 | 75.89% | 56.21% | 59.96% | 61.20% | 65.02% |
| bte | 89.77% | 77.27% | 79.79% | 67.39% | 86.37% |
| dragnet | 88.06% | 92.38% | 80.11% | 66.00% | 87.73% |
| ensemble_best | 90.27% | 92.25% | 81.45% | 76.35% | 93.73% |
| ensemble_majority | 89.52% | 93.32% | 81.35% | 75.10% | 93.60% |
| ensemble_weighted | **92.04%** | 92.08% | **84.23%** | 77.71% | 92.57% |
| extractnet | 84.16% | 85.52% | 69.23% | 62.45% | 86.66% |
| go_domdistiller | 88.45% | 91.07% | 78.64% | 72.99% | 85.91% |
| goose3 | 79.82% | 92.89% | 76.29% | 70.09% | 86.11% |
| html_text | 77.02% | 56.71% | 60.41% | 60.66% | 64.89% |
| inscriptis | 75.04% | 53.89% | 59.44% | 59.24% | 64.41% |
| justext | 86.28% | 82.29% | 78.51% | 64.86% | 81.40% |
| lxml_cleaner | 77.34% | 56.56% | 65.41% | 69.43% | 61.76% |
| news_please | 85.52% | 92.29% | 74.45% | 64.40% | 85.59% |
| newspaper3k | 85.53% | 92.29% | 74.45% | 64.45% | 85.60% |
| readability | 89.72% | 93.14% | 80.62% | 68.46% | 91.85% |
| resiliparse | 88.10% | 90.38% | 72.40% | 78.54% | 83.88% |
| trafilatura | 90.68% | 91.99% | 83.96% | 79.02% | 87.96% |
| web2text | 91.81% | 80.90% | 82.87% | 69.56% | 87.06% |
| xpath_text | 76.15% | 56.57% | 60.27% | 61.50% | 64.27% |

| System | cleaneval (738) | readability (115) | scrapinghub (181) |
|---|---:|---:|---:|
| FolioSift 0.4.0 | 90.98% | **96.82%** | **97.70%** |
| boilernet | 86.78% | 80.50% | 84.42% |
| boilerpipe | 80.72% | 82.60% | 85.46% |
| bs4 | 87.34% | 75.32% | 63.07% |
| bte | 88.37% | 82.71% | 82.20% |
| dragnet | 76.38% | 78.22% | 89.54% |
| ensemble_best | 90.93% | 92.41% | 94.16% |
| ensemble_majority | 90.11% | 89.91% | 94.74% |
| ensemble_weighted | **91.65%** | 95.07% | 93.73% |
| extractnet | 80.80% | 79.37% | 84.56% |
| go_domdistiller | 85.97% | 91.44% | 91.85% |
| goose3 | 79.06% | 76.07% | 87.80% |
| html_text | 87.62% | 76.07% | 63.41% |
| inscriptis | 87.55% | 76.55% | 62.11% |
| justext | 88.11% | 53.45% | 72.62% |
| lxml_cleaner | 85.35% | 82.07% | 75.52% |
| news_please | 80.16% | 79.41% | 90.44% |
| newspaper3k | 80.18% | 79.52% | 90.46% |
| readability | 86.95% | 86.35% | 91.72% |
| resiliparse | 87.75% | 91.90% | 94.19% |
| trafilatura | 85.68% | 93.41% | 94.06% |
| web2text | 91.20% | 86.76% | 82.32% |
| xpath_text | 72.19% | 76.33% | 63.55% |
