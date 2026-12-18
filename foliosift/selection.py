"""Select article prose, structured entries and supporting text in source order."""
import re

from .rank import PROMPT

CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff]")


def is_body(block):
    return block.body or "article" in block.semantics.split() or "article" in block.region


def choose(records):
    blocks = [r[0] for r in records]
    compact = len(blocks) <= 12
    prose = [b for b in blocks if b.tag == "p" and b.links < .35
             and not b.excluded and len(b.text) >= 75 and "li" not in b.region.split()]
    length = sum(len(b.text) for b in prose)
    structured = sum(len(b.text) for b in blocks if b.tag in ("li", "td", "th", "pre")
                     and not b.excluded and not b.noise and b.links < .5)
    discussion = sum("forum" in b.semantics for b in blocks) > 4 or (
        sum("thread" in b.semantics for b in blocks) > 4 and not any(b.body for b in prose)
    )
    focused = length >= 300 and any(is_body(b) for b in prose) and not discussion
    article = (length >= 150 or (structured < 200 and not compact)) and not discussion
    # Prefer one titled article to a following stream of untitled story cards.
    owners = {b.owner for b in blocks if b.tag == "h1" and b.owner}
    primary = next(iter(owners)) if len(owners) == 1 and article else 0
    if primary and sum(len(b.text) for b in prose if b.owner == primary) < 350:
        primary = 0
    cards = sum(b.tag in ("h2", "h3") and b.links > .7 for b in blocks)
    catalog = cards >= 4 and not primary and (length < 1200 or not focused)
    story = any(len(b.text) >= 240 and b.tag in ("div", "p", "article")
                and b.links < .25 and not b.noise for b in blocks)
    grid = not compact and (discussion or (
        not story and (catalog or (not focused and structured > 150))
    ))
    if not primary and not focused and sum("product" in b.semantics or "result" in b.semantics for b in blocks) >= 5:
        grid = True
    if any(b.body and len(b.text) >= 120 for b in blocks) and not discussion:
        grid = False
    seen = {}
    lines = []
    for block, prior, layout, inside, between, nearby, structure in records:
        text = block.text
        if primary and block.owner and primary != block.owner:
            continue
        if block.ticker and length >= 150:
            continue
        if block.excluded or (not lines and not compact and block.tag == "h1" and article):
            continue
        if block.noise in {"menu", "navigation", "nav"} and block.links > .5:
            continue
        if len(text) < 140 and (PROMPT.search(text) or block.noise in {
            "byline", "author", "social", "share", "sharing", "breadcrumb", "menu"
        }):
            continue
        if grid:
            # A list of links may itself be the content of a catalog.
            if structure >= -.10 and not block.ticker:
                lines.append(text)
            continue
        if article:
            if block.noise in {"comment", "comments", "commentlist", "related"} and not block.body:
                continue
            if inside and between and nearby >= 2 and block.links < .4 and not block.noise:
                prior += 1.25
            score = .75 * (.35 * layout + .65 * structure) + .25 * prior
            if focused and "li" in block.region.split() and (
                not is_body(block) or (block.noise == "widget" and block.tag != "li")
            ):
                continue
            if focused and block.noise in {"sidebar", "widget"} and not inside and not block.body:
                score -= 2
            if block.tag == "p" and is_body(block) and len(text) >= 80 and not block.marginal:
                if block.noise in {"share", "social"}:
                    score += 2.1
            if focused and block.tag == "p" and block.noise == "widget" and not inside:
                score -= 2
            if inside and block.tag in ("p", "td") and CJK.search(text) and not block.noise:
                score += 1.4
            if block.tag == "pre" and not block.marginal and inside:
                score += 1.5
            if score < (.60 if length else .25):
                continue
        elif .9 * structure + .1 * layout < -.45 and not (
            compact and block.article and block.tag == "p"
            and not block.marginal and not block.noise and block.links < .5
        ):
            continue
        parent = block.path[:-1]
        if not compact and len(text) >= 60 and seen.get(text, parent) != parent:
            continue
        seen[text] = parent
        lines.append(text)
    if not lines and compact:
        lines = [b.text for b in blocks if b.tag in (
            "p", "pre", "blockquote", "body", "div", "h2", "article", "main", ""
        ) and not (b.excluded or (b.marginal and not b.article) or b.noise or PROMPT.search(b.text))]
    return "\n".join(lines)
