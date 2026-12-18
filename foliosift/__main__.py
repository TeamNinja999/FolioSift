"""Read a page from disk, stdin or an explicit HTTP(S) URL."""
import argparse
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

from . import __version__, extract


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=f"FolioSift {__version__}")
    parser.add_argument("source", help="HTML path, URL or - for stdin")
    parser.add_argument("--json", action="store_true", help="include source and text")
    parser.add_argument("-o", "--output", type=Path, help="write UTF-8 to a file")
    args = parser.parse_args()
    try:
        if args.source == "-":
            html = sys.stdin.buffer.read()
        elif args.source.startswith(("https://", "http://")):
            request = Request(args.source, headers={"User-Agent": f"FolioSift/{__version__}"})
            with urlopen(request, timeout=20) as response:
                html = response.read(10000001)
                if len(html) > 10000000:
                    parser.error("remote page exceeds 10 MB")
        else:
            html = Path(args.source).read_bytes()
        text = extract(html)
        if args.json:
            text = json.dumps({"source": args.source, "text": text}, ensure_ascii=False)
        if args.output:
            args.output.write_text(text + "\n", encoding="utf-8")
        else:
            sys.stdout.buffer.write((text + "\n").encode())
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
