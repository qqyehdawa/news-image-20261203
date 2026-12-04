#!/usr/bin/env python3
"""make.fun entry program: writes the bundled image to /output/entry.png.

Deterministic by construction: it copies the exact bytes of entry.png
(no network, no randomness, no timestamps). Running it twice produces
identical output bytes.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

# PNG files start with this 8-byte signature; refuse anything else so a
# corrupt or swapped-in file fails loudly instead of shipping silently.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    if not SRC.is_file():
        return fail(f"missing source image: {SRC}")
    data = SRC.read_bytes()
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        return fail("source image is not a valid PNG file")
    # The grader runs the program with /output present; locally, without it,
    # fall back to a sibling output/ directory so the same code can be tested.
    if Path("/").exists() and os.access("/", os.W_OK) and Path("/output").exists():
        out_dir = Path("/output")
    else:
        out_dir = HERE / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    # Confirm the copy is byte-identical to the source before reporting ok.
    if hashlib.sha256(dest.read_bytes()).hexdigest() != hashlib.sha256(data).hexdigest():
        return fail("copied image does not match the source")
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
