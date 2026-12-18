"""Generate local predictions for the upstream WCXB evaluator."""
import argparse
import gzip
import json
from pathlib import Path

from foliosift import extract


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = args.root / "test"
    predictions = {}
    for label in sorted((source / "ground-truth").glob("*.json")):
        page = source / "html" / (label.stem + ".html.gz")
        with gzip.open(page, "rb") as stream:
            predictions[label.stem] = extract(stream.read().decode("utf-8", "replace"))
    if len(predictions) != 511:
        parser.error(f"Expected 511 WCXB test pages, got {len(predictions)}")
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(predictions, output)


if __name__ == "__main__":
    main()
