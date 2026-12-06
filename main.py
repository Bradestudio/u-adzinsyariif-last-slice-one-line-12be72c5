#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty entry.

Writes the single 108-character line about the last slice of pizza
left in the box to /output/entry.txt, byte for byte. The entry is
one sentence, one line, and must survive the sandbox unchanged.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os
import sys

INVISIBLE = (0x00A0, 0x200B, 0xFEFF)


def fail(message):
    sys.exit("entry rejected: " + message)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as handle:
        data = handle.read()
    try:
        line = data.decode("utf-8")
    except UnicodeDecodeError:
        fail("entry.txt is not valid UTF-8")
    body = line[:-1] if line.endswith("\n") else line
    if not 1 <= len(body) <= 280:
        fail("entry line must be 1-280 characters, got %d" % len(body))
    if "\n" in body or "\r" in body:
        fail("entry line must be a single line")
    if any(ord(ch) in INVISIBLE for ch in body):
        fail("entry line must not contain invisible characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in body):
        fail("entry line must not contain control characters")
    if body != body.strip():
        fail("entry line must not have leading or trailing whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    print("wrote %s (%d chars, %d bytes)" % (target, len(body), len(data)))


if __name__ == "__main__":
    main()
