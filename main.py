#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single original sentence to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Nobody is too busy; they just decided you are not worth replying to yet."

# The competition gate: exactly one sentence, 1-200 characters.
MAX_CHARS = 200


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
