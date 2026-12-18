"""Fit the second-stage model from the WCXB development split only."""
import gzip
import hashlib
import json
import random
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

import numpy as np

from foliosift.blocks import parse
from foliosift.context import rows


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def samples(path):
    target = json.loads(path.read_text("utf-8"))["ground_truth"].get("main_content")
    reference = tokenize(target or "")
    if not reference:
        return []
    page = path.parents[1] / "html" / (path.stem + ".html.gz")
    blocks = parse(gzip.decompress(page.read_bytes()).decode("utf-8", "replace"))
    phrases = set(zip(reference, reference[1:], reference[2:]))
    pairs = set(zip(reference, reference[1:]))
    singles = set(reference)
    examples = []
    for block, row in zip(blocks, rows(blocks)):
        words = tokenize(block.text)
        if not words:
            continue
        if len(words) == 1:
            share = int(words[0] in singles)
        elif len(words) == 2:
            share = int(tuple(words) in pairs)
        else:
            share = sum(t in phrases for t in zip(words, words[1:], words[2:])) / (len(words)-2)
        if .2 < share < .7:
            continue
        examples.append((row, int(share >= .7), min(7, len(words)**.5)))
    rng = random.Random(path.stem)
    return rng.sample(examples, min(90, len(examples)))


def identity(path):
    """Check only the source hostname and bytes, never test annotations."""
    url = json.loads(path.read_text("utf-8")).get("url") or ""
    html = path.parents[1] / "html" / (path.stem + ".html.gz")
    return urlsplit(url).hostname, hashlib.sha256(gzip.decompress(html.read_bytes())).digest()


def collect(root, output):
    paths = sorted((root / "dev" / "ground-truth").glob("*.json"))
    if len(paths) != 1497:
        raise ValueError("Expected 1,497 WCXB development pages")
    with ProcessPoolExecutor(5) as pool:
        test = sorted((root / "test" / "ground-truth").glob("*.json"))
        if len(test) != 511:
            raise ValueError("Expected 511 WCXB test pages")
        hosts, hashes = map(set, zip(*pool.map(identity, test)))
        paths = [p for p, (host, digest) in zip(paths, pool.map(identity, paths))
                 if host and host not in hosts and digest not in hashes]
        print(len(paths), "development pages after exclusions", flush=True)
        batches = pool.map(samples, paths)
        x, y, w = zip(*(ex for batch in batches for ex in batch))
    np.savez(output, x=np.asarray(x), y=np.asarray(y), w=np.asarray(w))


if __name__ == "__main__":
    collect(Path(sys.argv[1]), Path(sys.argv[2]))
