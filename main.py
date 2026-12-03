#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single original sentence to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Nobody is too busy; they just decided you are not worth replying to yet."

def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
