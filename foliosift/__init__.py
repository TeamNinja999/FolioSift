"""FolioSift: standalone main text extraction from static HTML."""
from .blocks import parse
from .rank import select

__version__ = "0.3.0"


def extract(html: bytes | str) -> str:
    """Return plain text without network access or external dependencies."""
    return select(parse(html)) if html and html.strip() else ""
