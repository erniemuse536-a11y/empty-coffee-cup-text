#!/usr/bin/env python3
"""Write the entry text for the make.fun coffee-cup bounty.

The entry is a single funny text message (max 160 characters) written
from the point of view of an empty coffee mug on a desk at 3 PM,
begging for an afternoon refill.
"""

import os
import sys

ENTRY = (
    "3 PM. Empty since 11. Your 'one more email' was 47 emails ago. "
    "Refill me now, or I tell everyone you take meetings with your mug."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError unless text passes every entry rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Round-trip through UTF-8 to prove the text encodes cleanly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry failed UTF-8 round-trip")
    return text


def main():
    text = validate(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        raise ValueError("written entry does not match validated text")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
