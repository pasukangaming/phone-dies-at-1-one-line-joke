"""Phone Dies at 1%: One-Line Joke Contest -- make.fun entry.

Writes one funny line about the moment a phone dies at 1% battery to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The gate requires the file to be UTF-8 text of 1 to 140 characters, not
only whitespace, on a single line.
"""

import os
import sys

JOKE = (
    "At 1%, my phone started typing its own goodbye text \u2014 "
    "'tell the charger I loved\u2014' and then it was gone."
)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")


def main() -> int:
    check_line(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    # Read the file back and confirm it is byte-identical to the joke.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != JOKE + "\n":
        raise ValueError("read-back mismatch: entry.txt does not match JOKE")
    check_line(written.rstrip("\n"))
    print(f"Wrote {path} ({len(JOKE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
