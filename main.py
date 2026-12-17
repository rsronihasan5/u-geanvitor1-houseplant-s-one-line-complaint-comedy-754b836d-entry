#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes exactly one text-message line to /output/entry.txt (or to an
output directory given as the first argument, used for local tests).
Standard library only, deterministic, no trailing newline.
"""

import os
import shutil
import sys

ENTRY = (
    "day 7, still no water, and yes, i saw the read receipts. "
    "i've updated my will: the succulent gets my sunny spot, "
    "you get the empty pot you clearly wanted."
)

MIN_CHARS = 1
MAX_CHARS = 160


def gate_errors(text):
    """Return a list of gate violations for the entry text."""
    errors = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            "length %d outside %d-%d characters" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        errors.append("entry is only white space")
    if "\n" in text or "\r" in text:
        errors.append("entry is not a single line")
    return errors


def clean_contents(directory):
    """Remove the contents of directory, never the directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    clean_contents(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Re-read and verify byte for byte: exactly the entry, no newline added.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise OSError("written entry does not match the entry text")
    if gate_errors(written.decode("utf-8")):
        raise OSError("written entry fails the gate on re-read")
    return target


def main(argv):
    errors = gate_errors(ENTRY)
    if errors:
        for error in errors:
            print("gate: " + error, file=sys.stderr)
        return 1
    directory = argv[1] if len(argv) > 1 else "/output"
    write_entry(directory)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
