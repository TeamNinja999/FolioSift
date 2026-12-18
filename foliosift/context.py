"""Measure page structure around each block without using site-specific rules."""
import re
from collections import Counter, defaultdict
from itertools import accumulate

from .regions import region_rows
from .rank import features, predict
from .model import TREES

REGIONS = "article main aside nav footer header form figcaption table pre blockquote ul ol".split()
CUES = (
    "main", "article story news", "post entry", "comment thread forum",
    "content", "product description price", "card result", "title", "meta date time author",
    "caption", "toc links tags", "navigation dialog banner modal sticky hidden breadcrumb",
    "recommendations related more teaser excerpt preview", "body docs documentation markdown richtext"
)
GROUPS = [set(group.split()) for group in CUES]
ACTION = re.compile(r"^(?:log in|see also|next|previous|contact us|print|email|facebook|"
                    r"twitter|listen|save|skip to|back to|report|reply|show more|view all)\b", re.I)


def rows(blocks):
    """Describe proximity to prose and headings, siblings and repeated regions."""
    if not blocks:
        return
    base = list(features(blocks))
    prior = [predict(row, TREES) for row in base]
    lengths = [len(b.text) for b in blocks]
    offsets = list(accumulate(lengths, initial=0))
    total = offsets[-1]
    n = len(blocks)
    copies = Counter(b.text for b in blocks)
    seen = set()
    groups = defaultdict(lambda: [0, 0, 0, 0])
    for i, b in enumerate(blocks):
        for key in b.path[-4:]:
            group = groups[key]
            group[0] += 1
            group[1] += lengths[i]
            group[2] += lengths[i] * b.links
            group[3] += max(0, prior[i])
    h1 = next((i for i, b in enumerate(blocks) if b.tag == "h1"), -1)
    main = sum(lengths[i] for i, b in enumerate(blocks) if b.article)
    strong = [i for i, val in enumerate(prior) if val >= 2 and lengths[i] >= 70]
    first, last = (strong[0], strong[-1]) if strong else (-1, n)
    regions = region_rows(blocks)
    for i, b in enumerate(blocks):
        hints = set(b.semantics.split())
        tags = set(b.region.split())
        text = b.text
        row = base[i] + [
            prior[i], n, total, i / n, offsets[i] / total, lengths[i] / total,
            main / total, h1 >= 0, i - h1, i - first, last - i, len(strong),
            copies[text], text in seen, b.excluded, bool(ACTION.search(text)),
            len(text.split()), sum(c.isupper() for c in text) / lengths[i],
            int(b.noise in ("author", "byline", "tags", "share", "social", "sharing")),
            int(b.noise in ("navigation", "sidebar", "related", "menu", "nav", "cookie")),
        ]
        seen.add(text)
        row.extend(tag in tags for tag in REGIONS)
        row.extend(bool(hints & group) for group in GROUPS)
        for key in (b.path[-2:-1] or (None,), b.path[-3:-2] or (None,)):
            count, size, linked, evidence = groups[key[0]]
            row.extend((count, size/total, linked/max(1, size), evidence/max(1, count)))
        for step in (-1, 1):
            j = i + step
            window = range(j, max(-1, min(n, i + step * 6)), step)
            row.extend((
                prior[j] if 0 <= j < n else -9,
                lengths[j] if 0 <= j < n else 0,
                sum(prior[k] for k in window),
                sum(lengths[k] for k in window),
                sum(blocks[k].links for k in window),
                sum(blocks[k].path[:-1] == b.path[:-1] for k in window),
            ))
        yield row + next(regions)
