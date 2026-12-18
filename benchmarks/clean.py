"""Run the untouched CleanEval pairs using Zyte's four-token shingle metrics."""
import json
import re
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

from foliosift.blocks import decode
from .independent import run


if __name__ == "__main__":
    base = Path(sys.argv[2]) / "src/main/resources/cleaneval"
    truth, pages = {}, {}
    for p in sorted((base / "clean").glob("*.txt")):
        source = base / "orig" / (p.stem + ".html")
        text = decode(p.read_bytes())
        text = re.sub(r"^URL:.*", "", text)
        truth[p.stem] = {"articleBody": re.sub(r"</?[hlp]>", " ", text)}
        pages[p.stem] = decode(source.read_bytes())
    with ProcessPoolExecutor(5) as pool:
        print(json.dumps(run(truth, pages, pool), indent=2))
