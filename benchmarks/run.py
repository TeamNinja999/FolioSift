"""Run from the repository root with python -m benchmarks.run PATH_TO_TRAFILATURA."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from functools import cache

from trafilatura import extract
from trafilatura.utils import decode_file
from readability import Document
from goose3 import Goose

tests = str(Path(sys.argv[1]).resolve() / "tests")
sys.path.insert(0, tests)
from eval_common import EXTRACT_OPTS, ConfusionMatrix, count_item, load_evaldata, read_corpus

goose = cache(Goose)


def measure(pair):
    item, html = pair
    from foliosift import extract as sift
    outputs = {}
    errors = []
    for name, fn in [
        ("standard", lambda: extract(html, **EXTRACT_OPTS)),
        ("precision", lambda: extract(html, favor_precision=True, **EXTRACT_OPTS)),
        ("recall", lambda: extract(html, favor_recall=True, **EXTRACT_OPTS)),
        ("readability", lambda: Document(decode_file(html)).summary()),
        ("goose", lambda: goose().extract(raw_html=html).cleaned_text),
    ]:
        try:
            outputs[name] = fn() or ""
        except Exception as exc:
            errors.append((name, type(exc).__name__))
            outputs[name] = ""
    outputs["FolioSift"] = sift(html)
    return {k: count_item(item, v) for k, v in outputs.items()}, errors


if __name__ == "__main__":
    data = load_evaldata(tests)
    docs = read_corpus(tests, data)
    totals = {}
    failures = {}
    with ProcessPoolExecutor(5) as pool:
        for i, (results, errors) in enumerate(pool.map(measure, [(data[u], docs[u][1]) for u in docs]), 1):
            for key, counts in results.items():
                totals.setdefault(key, ConfusionMatrix()).add(counts)
            for name, error in errors:
                failures[name] = failures.get(name, 0) + 1
            if i % 100 == 0:
                print(i, file=sys.stderr, flush=True)
    print(json.dumps({"pages": len(docs), "errors": failures, "counts": {k: vars(v) for k,v in totals.items()},
                      "scores": {k: v.scores() for k,v in totals.items()}}, indent=2))
