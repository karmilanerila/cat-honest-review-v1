#!/usr/bin/env python3
"""Cat's honest review of its human.

One line, 115 characters: the cat reviews its human in the voice of a
two-star review. The concrete detail doing the work is the laptop that
has become the cat's bed; the twist is the cat deleting the human's
meeting with one paw, and the second beat is the boss asking who is
replying -- and the cat answering as the human.
"""

import os

ENTRY = (
    "Two stars. He types on my laptop bed, so I deleted his meeting "
    "with one paw. His boss replied: 'Who is this?' I am."
)


def check_entry(text):
    """Mirror the sealed gate: 1-120 UTF-8 characters, not only whitespace."""
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    entry = check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    # Read back and confirm the file on disk is byte-identical to what
    # we intended: no trailing newline, no encoding surprise.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("entry.txt on disk does not match the entry")
    print("wrote %s (%d chars)" % (path, len(entry)))


if __name__ == "__main__":
    main()
