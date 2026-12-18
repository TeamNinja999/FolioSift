"""Evaluate the Webis combined archive and summarize archived ROUGE-Lsum scores."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
import io
import json
from pathlib import Path
from statistics import mean
import sys
import tarfile

from nltk import sent_tokenize
from foliosift import extract, __version__


def align(ref, candidate, masks):
    # A bit marks each column where the LCS length increases in this row.
    rows = [0]
    for word in ref:
        last = rows[-1]
        bits = last | masks.get(word, 0)
        rows.append(bits & ~(bits - (2 * last + 1)))
    i, j = len(ref), len(candidate)
    while i and j and rows[i]:
        if ref[i - 1] == candidate[j - 1]:
            yield i - 1
            i -= 1
            j -= 1
        elif (rows[i] & ((1 << (j-1))-1)).bit_count() > (rows[i-1] & ((1 << j)-1)).bit_count():
            j -= 1
        else:
            i -= 1


def score(target, prediction):
    candidates = [tuple(s.split()) for s in sent_tokenize(prediction)]
    exact = set(candidates)
    index = defaultdict(set)
    masks = []
    remaining = Counter()
    for k, sentence in enumerate(candidates):
        mask = defaultdict(int)
        for j, word in enumerate(sentence):
            mask[word] |= 1 << j
            index[word].add(k)
        masks.append(mask)
        remaining.update(sentence)
    total = sum(remaining.values())
    hits = 0
    for sentence in sent_tokenize(target):
        ref = tuple(sentence.split())
        total += len(ref)
        if ref in exact:
            matched = range(len(ref))
        else:
            matched = set()
            for k in set().union(*(index[w] for w in set(ref))):
                matched.update(align(ref, candidates[k], masks[k]))
                if len(matched) == len(ref):
                    break
        for i in matched:
            if remaining[ref[i]]:
                remaining[ref[i]] -= 1
                hits += 1
    return 2 * hits / total if total else 1.0


def evaluate(args):
    name, html, target = args
    return name, score(target, extract(html.decode('utf-8')))


def main(combined, metrics):
    pages, truth = {}, {}
    scores = defaultdict(lambda: defaultdict(list))
    with tarfile.open(metrics, 'r|xz') as archive:
        for item in archive:
            if '/rouge/' in item.name and item.name.endswith('.csv'):
                for row in csv.DictReader(io.StringIO(archive.extractfile(item).read().decode('utf8'))):
                    scores[row['model']][row['dataset']].append(float(row['f1']))
    with tarfile.open(combined, 'r|xz') as archive:
        for item in archive:
            path = Path(item.name)
            if path.suffix == '.html':
                pages[path.parent.name, path.stem] = archive.extractfile(item).read()
            elif path.suffix == '.jsonl' and path.parent.name == 'ground-truth':
                for line in archive.extractfile(item):
                    data = json.loads(line)
                    truth[path.stem, data['page_id']] = data.get('plaintext') or ''
    jobs = ((key[0], pages[key], truth[key]) for key in truth)
    with ProcessPoolExecutor(5) as pool:
        for i, (name, value) in enumerate(pool.map(evaluate, jobs, chunksize=4)):
            scores['FolioSift ' + __version__][name].append(value)
            if i % 500 == 0:
                print(i, len(truth), file=sys.stderr, flush=True)
    print(json.dumps({model: {name: dict(pages=len(vals), f1=mean(vals))
                              for name, vals in datasets.items()}
                      for model, datasets in scores.items()}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main(*sys.argv[1:])
