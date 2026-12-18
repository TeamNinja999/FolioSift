"""Summarize recurring block templates and boundaries across a document."""
from collections import Counter, defaultdict
import re

HEADING = {"h1", "h2", "h3", "h4"}
PRICE = re.compile(r"(?:[$€£¥₹]\s*\d|\d\s*(?:USD|EUR|GBP|€))", re.I)
CHROME = re.compile(r"\b(?:all rights reserved|privacy policy|sign up|log in|"
                    r"cookies?|terms of use|advertisement|subscribe|javascript)\b", re.I)


def region_rows(blocks):
    sizes = [len(b.text) for b in blocks]
    total = sum(sizes) or 1
    n = len(blocks)
    kinds = [(b.tag, len(b.path), b.region, b.semantics, b.noise) for b in blocks]
    families = defaultdict(list)
    heights = Counter()
    cluster = defaultdict(Counter)
    main_title = next((i for i, b in enumerate(blocks) if b.tag == "h1"), None)
    markers = [i for i, b in enumerate(blocks) if b.tag in HEADING and not b.excluded]
    boundaries = [i for i, b in enumerate(blocks) if b.excluded]
    for i, b in enumerate(blocks):
        families[kinds[i]].append(i)
        for key in b.path:
            heights[key] += sizes[i]
        for key in b.path[-5:]:
            group = cluster[key]
            group["text"] += sizes[i]
            group["links"] += sizes[i]*b.links
            group["head"] += b.tag in HEADING
            group["prose"] += b.tag == "p"
            group["count"] += 1
    family_stats = {}
    for kind, indices in families.items():
        mass = sum(sizes[i] for i in indices)
        family_stats[kind] = [
            len(indices), mass/total, mass/len(indices),
            sum(blocks[i].links for i in indices)/len(indices),
            (indices[-1]-indices[0])/max(1, len(indices)-1)
        ]
    page = [
        sum(b.links*l for b, l in zip(blocks, sizes))/total,
        sum(l for b, l in zip(blocks, sizes) if b.tag == "p" and l >= 90)/total,
        sum(l for b, l in zip(blocks, sizes) if b.tag in ("td", "li", "th", "pre"))/total,
        len(markers), len(families)/max(1, n), max(sizes, default=0),
        sum(bool(PRICE.search(b.text)) for b in blocks),
        sum("comment" in b.semantics for b in blocks),
        sum("product" in b.semantics for b in blocks)
    ]
    title_path = set(blocks[main_title].path) if main_title is not None else set()
    seen = Counter()
    previous = -1
    for i, b in enumerate(blocks):
        kind = kinds[i]
        if b.tag in HEADING:
            previous = i
        common = [k for k in b.path if k in title_path]
        fields = [
            i-previous if previous >= 0 else -1, i < (main_title or 0),
            len(common), len(b.path)-len(common), heights[common[-1]]/total if common else 0,
            bool(PRICE.search(b.text)), bool(CHROME.search(b.text)),
            b.text.endswith((":", "…", "...")), b.tag in ("h2", "h3"),
            len(b.text) / max(1, max(sizes[i-3 if i >= 3 else 0:i+4])),
            seen[kind]/len(families[kind]), i-families[kind][0], families[kind][-1]-i,
            i < (markers[0] if markers else 0), i > (markers[-1] if markers else n),
            i < (boundaries[0] if boundaries else 0), i > (boundaries[-1] if boundaries else n),
        ]
        seen[kind] += 1
        for depth in (2, 3, 4, 5):
            key = b.path[-depth] if len(b.path) >= depth else None
            g = cluster[key]
            fields.extend((g["head"], g["prose"], g["count"], heights[key]/total,
                           g["links"]/max(1, g["text"])))
        for step in (1, -1):
            j = i+step
            if 0 <= j < n:
                neighbor = blocks[j]
                fields.extend((len(set(b.path).intersection(neighbor.path)), neighbor.excluded,
                               neighbor.tag in HEADING, neighbor.links, kinds[j] == kind))
            else:
                fields.extend((-1, 0, 0, 0, 0))
        yield page + family_stats[kind] + fields
