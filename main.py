"""Copy the single-word Monday replacement from entry.txt to the output dir.

Reads entry.txt next to this script, checks it is exactly one word of
1 to 20 characters, and writes it byte-identical to entry.txt inside the
output directory. Standard library only.
"""

import os
import sys
from pathlib import Path


def validate_entry(text: str) -> str | None:
    """Return an error message when text is not exactly one word, else None."""
    word = text.strip()
    if not word:
        return "entry.txt is empty or only whitespace"
    if len(word) > 20:
        return f"word is {len(word)} characters, over the 20-character limit"
    if len(word.split()) != 1:
        return "entry.txt holds more than one word"
    if any(ch.isspace() for ch in word):
        return "word contains whitespace"
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        data = source.read_bytes()
    except OSError as exc:
        print(f"cannot read entry.txt: {exc}", file=sys.stderr)
        return 1

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    error = validate_entry(text)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
