"""Convert HTML events to ordered blocks with compact ancestry information."""
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from unicodedata import normalize

VOID = set("area base br col embed hr img input link meta param source track wbr".split())
BLOCK = set(("article section main body header footer div p figure figcaption blockquote "
             "pre li ol ul dd dl dt table tr th td address aside nav h1 h2 h3 h4 h5 h6 form").split())
SKIP = set(("script style template svg noscript iframe title button select textarea canvas "
            "audio video dialog").split())
BAD = re.compile(r"\b(?:nav(?:igation)?|menu|comments?|commentlist|sidebar|footer|cookie\w*|"
                 r"newsletter|share|sharing|social|promo|sponsored|related|recommend\w*|"
                 r"advert\w*|ads?|subscribe|byline|author|breadcrumb\w*|outbrain|"
                 r"pagination|toolbar|tags?|copyright|widget|most read|popular|paywall)\b")
GOOD = re.compile(r"\b(?:articlebody|article body|story body|post content|entry content|"
                  r"article content|story content|post body|article text|main content|prose)\b")


def decode(raw):
    if isinstance(raw, str):
        return raw
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16", "replace")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        match = re.search(rb'charset\s*=\s*["\x27 ]*([\w.-]+)', raw[:8192], re.I)
        if match:
            try:
                return raw.decode(match[1].decode("ascii"))
            except (LookupError, UnicodeError, ValueError):
                pass
        return raw.decode("cp1252", "replace")


@dataclass(slots=True)
class Block:
    text: str
    tag: str
    links: float
    path: tuple
    article: bool
    body: bool
    noise: str
    marginal: bool
    excluded: bool
    region: str
    semantics: str
    owner: int = 0
    ticker: bool = False


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.parts = []
        self.blocks = []
        self.counter = self.linked = 0

    def flush(self):
        text = normalize("NFC", " ".join("".join(self.parts).split()))
        if text:
            nodes = [f for f in self.stack if f[0] in BLOCK]
            tags = {f[0] for f in nodes}
            self.blocks.append(Block(
                text, nodes[-1][0] if nodes else "", min(1, self.linked / len(text)),
                tuple(f[1] for f in nodes), bool(tags & {"article", "main"}),
                any(f[3] for f in self.stack), next((f[4] for f in reversed(self.stack) if f[4]), ""),
                bool(tags & {"aside", "footer", "header", "nav", "form", "figcaption"}),
                bool(tags & {"nav", "footer"}),
                " ".join(sorted(tags)),
                " ".join(f[5] for f in self.stack if f[5]),
                next((f[1] for f in nodes if f[0] == "article"), 0),
                any(f[6] for f in self.stack),
            ))
        self.parts.clear()
        self.linked = 0

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK or tag in ("br", "hr"):
            self.flush()
        if tag in VOID:
            return
        if self.stack and self.stack[-1][0] == "p" and tag in BLOCK:
            self.stack.pop()
        attr = dict(attrs)
        label = re.sub("[^a-z0-9]+", " ", " ".join(
            attr.get(k) or "" for k in ("class", "id", "role", "itemprop")
        ).lower())
        hidden = (tag in SKIP or "hidden" in attr or attr.get("aria-hidden") == "true"
                  or bool(re.search(r"(?:display\s*:\s*none|visibility\s*:\s*(?:hidden|collapse))", attr.get("style") or "", re.I))
                  or bool(self.stack and self.stack[-1][2]))
        self.counter += 1
        if len(self.stack) >= 512:
            raise ValueError("HTML exceeds 512 nesting levels")
        match = BAD.search(label) if tag not in {"html", "body", "main", "article"} else None
        hints = re.findall(r"\b(?:main|article|story|post|entry|comment|thread|forum|"
                           r"content|product|description|price|card|result|section|"
                           r"title|meta|date|time|author|caption|toc|links|tags|"
                           r"navigation|dialog|banner|modal|sticky|hidden|breadcrumb|"
                           r"recommendations|related|more|teaser|excerpt|preview|"
                           r"body|docs|documentation|markdown|richtext|news)\b", label)
        ticker = re.search(r"\b(?:breaking news|news ticker|trending|most popular)\b", label)
        self.stack.append((tag, self.counter, hidden, bool(GOOD.search(label)),
                           match.group() if match else "", " ".join(hints), bool(ticker)))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if tag in BLOCK:
                    self.flush()
                del self.stack[i:]
                return

    def handle_data(self, data):
        if self.stack and self.stack[-1][2]:
            return
        self.parts.append(data)
        if any(f[0] == "a" for f in self.stack):
            self.linked += len(data.strip())


def parse(html):
    reader = Reader()
    reader.feed(decode(html))
    reader.close()
    reader.flush()
    return reader.blocks
