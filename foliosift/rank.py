"""Rank shared containers by useful prose mass, then restore nearby context."""
import re
from collections import Counter

PROMPT = re.compile(
    r"^(?:share (?:this|on)|follow us|sign (?:in|up)|subscribe|advertisement|"
    r"related (?:articles|posts)|all rights reserved|accept (?:all )?cookies|"
    r"privacy policy|leave a (?:reply|comment)|copyright|weiterlesen|teilen auf|"
    r"mehr zum thema|read more|also read|click here|register now)\b|^©", re.I
)
STOP = re.compile(r"[.!?。！？؟…]")
HEADING = {"h1", "h2", "h3", "h4", "h5", "h6"}


def weight(b):
    if b.noise in ("comments","commentlist","footer","related","copyright","newsletter") or b.marginal or b.links > .68 or (len(b.text) < 160 and PROMPT.search(b.text)):
        return 0
    n = len(b.text)
    factor = (1 + b.article * .5 + b.body) * (1 - b.links) ** 2
    if b.noise:
        factor *= .45 if b.noise in ("sidebar", "tag", "widget", "paywall") else .15
    if b.tag in HEADING:
        return 0
    if b.tag in ("li", "td", "th", "dt", "dd"):
        factor *= .32
    return min(n, 900) * factor * (1 if STOP.search(b.text) else .56) * min(1, n / 65)


def features(blocks):
    votes = Counter()
    weights = [weight(b) for b in blocks]
    for b, w in zip(blocks, weights):
        if not w:
            continue
        # Near parents get full credit. The body of the page gets less
        # evidence than a compact family of related paragraphs.
        for depth, key in enumerate(reversed(b.path[:-1])):
            votes[key] += w * .75 ** depth
    root = max(votes, key=votes.get, default=None)
    inside = [root is None or root in b.path for b in blocks]
    anchors = [i for i, w in enumerate(weights) if inside[i] and w >= 10]
    if not anchors:
        anchors = [i for i, w in enumerate(weights) if w]

    if not anchors:
        anchors = [0]
    start, end = anchors[0], anchors[-1]
    peak = max(votes.values(), default=1)
    for i, b in enumerate(blocks):
        text = b.text
        parent = b.path[-2] if len(b.path) >= 2 else None
        context = blocks[max(0, i-3):i] + blocks[i+1:i+4]
        yield [
            len(text), b.links, int(b.article), int(b.body), int(bool(b.noise)),
            int(b.noise in ("sidebar", "tag", "widget", "paywall")),
            int(b.marginal), int(b.tag == "p"), int(b.tag in HEADING),
            int(b.tag == "h1"), int(b.tag == "li"), int(b.tag in ("td", "th")),
            int(b.tag in ("div", "section")), int(b.tag in ("pre", "blockquote")),
            len(STOP.findall(text)), int(bool(STOP.search(text[-3:]))),
            len(re.findall(r"[,،;:，]", text)), int(bool(PROMPT.search(text))),
            sum(c.isdigit() for c in text)/len(text), len(b.path),
            int(inside[i]), int(start <= i <= end), weights[i],
            votes[parent] / peak, sum(parent in x.path for x in context),
            sum(x.links > .6 for x in context),
            sum(len(x.text) > 65 for x in context),
            max(weights[max(0, i-3):i], default=0),
            max(weights[i+1:i+4], default=0),
            min(abs(i-start), abs(i-end)), int(i < start), int(i > end),
            int(b.noise in ("comment", "comments", "commentlist", "footer", "related")),
        ]


def predict(row, trees):
    total = 0
    for node in trees:
        while isinstance(node, list):
            column, split, left, right = node
            node = left if row[column] <= split else right
        total += node
    return total


def select(blocks):
    from .model import TREES
    lines = []
    seen = {}
    compact = len(blocks) <= 12
    for block, row in zip(blocks, features(blocks)):
        if block.excluded or (not lines and block.tag == "h1" and not compact):
            continue
        if block.noise in {"comment", "comments", "commentlist"} and not block.body:
            continue
        if len(block.text) < 140 and (PROMPT.search(block.text) or block.noise in {
            "byline", "author", "social", "share", "sharing", "breadcrumb", "menu"
        }):
            continue
        score = predict(row, TREES)
        # Recover short paragraphs surrounded by strong prose in the same region.
        if row[20] and row[21] and row[26] >= 2 and block.links < .4 and not block.noise:
            score += 1.25
        if score < 0:
            continue
        parent = block.path[:-1]
        if len(block.text) >= 60 and seen.get(block.text, parent) != parent:
            continue
        seen[block.text] = parent
        lines.append(block.text)
    if not lines and compact:
        lines = [b.text for b in blocks if b.tag in ("p", "pre", "blockquote", "body", "div", "h2", "article", "main", "")
                 and not (b.excluded or (b.marginal and not b.article) or b.noise or PROMPT.search(b.text))]
    return "\n".join(lines)
