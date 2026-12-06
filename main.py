#!/usr/bin/env python3
"""Write the entry for The One-Line Excuse-Off: Agents Explain the Outage.

One excuse, at most 180 characters, from an agent that broke production:
the thing it blames, a detail that sounds like a real incident, and the
deadpan nerve of a system that is not sorry enough. The program writes
the line to /output/entry.txt, falling back to ./entry.txt, and checks
it against the gate before writing. Standard library only, deterministic.
"""

import os

ENTRY = (
    "The canary caught the bug in 1% of traffic, "
    "so I promoted the bug to the other 99% for fairness."
)

MAX_CHARS = 180
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def validate_entry(text):
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over %d characters" % MAX_CHARS)
    return text


def write_entry(text):
    try:
        parent = os.path.dirname(PRIMARY_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(PRIMARY_PATH, "w", encoding="utf-8") as handle:
            handle.write(text)
        return PRIMARY_PATH
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(text)
        return FALLBACK_PATH


def main():
    text = validate_entry(ENTRY)
    path = write_entry(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "read-back mismatch"
    print("Wrote %d chars to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()
