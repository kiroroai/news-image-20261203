#!/usr/bin/env python3
"""Entry program for news-image-20261203 (Python 3.13, standard library only).

The Daily Ledger v3: 50 verified stories from Thursday 3 December 2026,
drawn by render.py in this repository into entry.png. v3 lays the page out
as three hero cards with drawn scenes, nine more illustrated lead cards, a
data strip (numbers, five moments, world map, DATE CHECK), and a 38-story
brief list, for skim-readability. This program only copies that image to
/output/entry.png, byte for byte, identically on every run.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG IHDR, or None when the file is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def sha256(path):
    """Hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    dims = png_size(dst)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        print("main.py: copied entry.png, but the gate refuses it:", file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        sys.exit(1)
    print(f"copied entry.png -> {dst} ({size} bytes, {dims[0]}x{dims[1]}, "
          f"sha256 {sha256(dst)})")


if __name__ == "__main__":
    main()
