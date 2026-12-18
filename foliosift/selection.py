"""Choose body text with different evidence for long reads and structured pages."""
from .rank import PROMPT


def choose(records):
    blocks = [row[0] for row in records]
    compact = len(blocks) <= 12
    prose = sum(len(b.text) for b in blocks if b.tag == "p" and b.links < .35
                and not b.excluded and len(b.text) >= 75)
    structured = sum(len(b.text) for b in blocks if b.tag in ("li", "td", "th", "pre") and not b.excluded and not b.noise and b.links < .5)
    article = prose >= 150 or (structured < 200 and not compact)
    seen = {}
    lines = []
    for block, prior, layout, inside, between, nearby in records:
        text = block.text
        if block.noise in {"comment", "comments", "commentlist"} and not block.body and article:
            continue
        if block.noise in {"menu", "navigation", "nav"} and block.links > .5:
            continue
        if block.excluded or (not lines and not compact and block.tag == "h1"):
            continue
        if len(text) < 140 and (PROMPT.search(text) or block.noise in {
            "byline", "author", "social", "share", "sharing", "breadcrumb", "menu"
        }):
            continue
        if article:
            if block.noise == "related" and not block.body:
                continue
            if inside and between and nearby >= 2 and block.links < .4 and not block.noise:
                prior += 1.25
            score = .75 * layout + .25 * prior
            if score < (.60 if prose else .25):
                continue
        elif layout < 0 and not (
            compact and block.article and block.tag == "p"
            and not block.marginal and not block.noise and block.links < .5
        ):
            continue
        parent = block.path[:-1]
        if len(text) >= 60 and seen.get(text, parent) != parent:
            continue
        seen[text] = parent
        lines.append(text)
    if not lines and compact:
        lines = [b.text for b in blocks if b.tag in (
            "p", "pre", "blockquote", "body", "div", "h2", "article", "main", ""
        ) and not (b.excluded or (b.marginal and not b.article) or b.noise or PROMPT.search(b.text))]
    return "\n".join(lines)
