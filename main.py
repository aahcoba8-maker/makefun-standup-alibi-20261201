#!/usr/bin/env python3
"""Standup Alibi Sprint entry for make.fun.

Writes one single-sentence excuse for missing the morning standup
meeting to entry.txt in the output directory.
"""

import os

ENTRY = "My neighbor's parrot learned to say 'standup is cancelled' and I believed him for twenty minutes."

# The gate allows 1-180 chars; the bounty brief caps the line at 160.
MAX_CHARS = 160


def output_dir():
    """Resolve the output directory, treating a blank env var as unset."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw.strip():
        return raw
    return os.path.dirname(os.path.abspath(__file__))


def main():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d-char cap" % (len(ENTRY), MAX_CHARS))
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
