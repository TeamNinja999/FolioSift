"""Score every WCXB test page with the upstream word-level F1 function."""
import gzip
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

from .independent import read, scorer


def summarize(items):
    return {key: mean(values) for key, values in zip(
        ("precision", "recall", "f1"), zip(*items)
    )}


if __name__ == "__main__":
    root = Path(sys.argv[1])
    truth = scorer.load_ground_truth("test")
    assert len(truth) == 511
    pages = [gzip.decompress((root / "test" / "html" / (k+".html.gz")).read_bytes())
             .decode("utf-8", "replace") for k in truth]
    scores = defaultdict(lambda: defaultdict(list))
    errors = defaultdict(list)
    with ProcessPoolExecutor(5) as pool:
        for k, (outputs, failed) in zip(truth, pool.map(read, pages)):
            record = truth[k]
            for name in failed:
                errors[name].append(k)
            for name, text in outputs.items():
                metrics = scorer.word_f1(text, record["main_content"])
                scores[name][record["page_type"]].append(metrics)
    report = {"pages": len(truth), "errors": dict(errors), "systems": {}}
    for name, groups in scores.items():
        report["systems"][name] = {
            "overall": summarize([row for group in groups.values() for row in group]),
            "categories": {category: {"pages": len(rows), **summarize(rows)}
                           for category, rows in sorted(groups.items())},
        }
    print(json.dumps(report, indent=2))
