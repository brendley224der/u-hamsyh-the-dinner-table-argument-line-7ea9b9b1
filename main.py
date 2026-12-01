#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one plain-text sentence -- a single line stating an unpopular food
opinion -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Pure Python standard library only; deterministic: the same line every run.
"""

import os

LINE = "Cereal is soup, and anyone who disagrees has never eaten it standing over the sink at 2 a.m."

# The gate the sealed scorer applies: /output/entry.txt must be UTF-8 text
# of 1 to 180 characters, not only white space, a single line. Check our own
# output against that gate before writing so a bad line fails loudly here
# instead of silently scoring 0 on the server.
MAX_CHARS = 180


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
