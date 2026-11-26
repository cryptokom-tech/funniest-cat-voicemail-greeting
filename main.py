#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry generator.

Writes the final entry text to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

ENTRY = "Hi, this is Biscuit. I can't come to the phone; I'm in a box I just knocked your keys into. Beep."
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    # UTF-8 encodable
    text.encode("utf-8")
    if not (1 <= len(text) <= 120):
        raise ValueError(f"entry length {len(text)} outside 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() == "":
        raise ValueError("entry must not be whitespace-only")


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read-back verification
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != ENTRY:
        raise ValueError("read-back mismatch")
    validate(read_back)


if __name__ == "__main__":
    main()
