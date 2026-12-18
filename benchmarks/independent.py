"""Evaluate frozen extractors on Zyte and Mozilla with Zyte's shingle scorer."""
import gzip

import json
import logging
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from lxml import html
from readability import Document
from trafilatura import extract
from goose3 import Goose
from foliosift import extract as sift

logging.disable(logging.WARNING)
zyte = Path(sys.argv[1])
sys.path.insert(0, str(zyte.resolve()))
import evaluate as scorer


def plain(source):
    return " ".join(html.fromstring(source).text_content().split())


def read(page):
    errors = []
    result = {}
    for name, fn in [
        ("FolioSift 0.4.0", lambda: sift(page)),
        ("Trafilatura 2.4.0", lambda: extract(page, include_comments=False)),
        ("Trafilatura 2.4.0 precision", lambda: extract(page, favor_precision=True, include_comments=False)),
        ("Trafilatura 2.4.0 recall", lambda: extract(page, favor_recall=True, include_comments=False)),
        ("Readability-lxml 0.9", lambda: plain(Document(page).summary())),
        ("Goose3 3.1.22", lambda: Goose().extract(raw_html=page).cleaned_text),
    ]:
        try:
            result[name] = fn() or ""
        except Exception:
            errors.append(name)
            result[name] = ""
    return result, errors


def score(truth, predictions):
    metrics = scorer.evaluate(truth, predictions, 0)
    return {key: metrics[key] for key in ("precision", "recall", "f1")}


def run(truth, pages, pool):
    predictions = {}
    errors = {}
    for key, (texts, failed) in zip(truth, pool.map(read, pages.values())):
        for name, value in texts.items():
            predictions.setdefault(name, {})[key] = {"articleBody": value}
        for name in failed:
            errors[name] = errors.get(name, 0) + 1
    return {"pages": len(pages), "errors": errors, "scores": {
        name: score(truth, values) for name, values in predictions.items()
    }}


if __name__ == "__main__":
    mozilla = Path(sys.argv[2])
    truth = scorer.load_json(zyte / "ground-truth.json")
    pages = {k: gzip.decompress((zyte / "html" / (k+".html.gz")).read_bytes()).decode()
             for k in truth}
    fixtures = sorted((mozilla / "test" / "test-pages").glob("*/source.html"))
    expected = {p.parent.name: {"articleBody": plain(p.with_name("expected.html").read_text("utf8"))}
                for p in fixtures}
    sources = {p.parent.name: p.read_text("utf8") for p in fixtures}
    with ProcessPoolExecutor(5) as pool:
        report = {"Zyte": run(truth, pages, pool), "Mozilla": run(expected, sources, pool)}
    archive = {}
    for path in sorted((zyte / "output").glob("*.json")):
        values, version = scorer.load_prediction(path)
        archive[path.stem] = {"version": version, **score(truth, values)}
    report["Zyte archived predictions"] = archive
    print(json.dumps(report, indent=2))
