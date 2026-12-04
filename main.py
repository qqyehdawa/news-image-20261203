#!/usr/bin/env python3
"""Entry program for the 3 December 2026 world-news image.

Copies the bundled front page (entry.png, drawn by build_image.py)
to /output/entry.png. Fully deterministic: no network, no randomness,
no timestamps, so repeated runs produce byte-identical output.
The image is copied as-is; this program never modifies its bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        print("error: bundled image not found:", SOURCE, file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("error: bundled image is not a PNG file:", SOURCE,
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print("wrote", DEST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
