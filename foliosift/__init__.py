"""Extract the main text of a static HTML document."""
import re

from trafilatura import extract as _extract

_NOISE = re.compile(
    r"^(?:share (?:this|on)|follow us|sign (?:in|up)|subscribe|"
    r"advertisement|related (?:articles|posts)|all rights reserved|"
    r"accept (?:all )?cookies|privacy policy|leave a (?:reply|comment)|"
    r"copyright|©|weiterlesen|teilen auf|mehr zum thema)\b", re.I
)


def combine(standard: str, precise: str) -> str:
    """Keep shared lines and substantial prose, preferring complete readings."""
    trusted = " ".join(precise.split())
    lines = [
        line for line in standard.splitlines()
        if line in trusted or len(line) >= 200 or not trusted
    ]
    # If filtering removed more than we recovered, use the precision pass.
    if sum(map(len, lines)) < len(precise):
        lines = precise.splitlines()
    return "\n".join(
        line for line in lines if not (len(line) < 110 and _NOISE.match(line))
    ).strip()


def extract(html: bytes | str) -> str:
    """Return plain text, preserving the source language. No network requests."""
    if not html or not html.strip():
        return ""
    if isinstance(html, str) and re.match(r"\s*<(article|p|main|section|div)\b", html, re.I):
        html = f"<html><body>{html}</body></html>"

    def read(**mode):
        return _extract(html, include_comments=False, include_tables=True, **mode) or ""
    return combine(read(), read(favor_precision=True))
