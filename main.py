#!/usr/bin/env python3
"""make.fun entrypoint for news-image-20261206.

Stdlib only: the grader runs this in python:3.13-slim with no Pillow
and no fonts, so all drawing happens ahead of time in gen.py. This
script only copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR
and asserts it respects the 1024x1024 judge cap.
"""
import os
import shutil
import struct


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    width, height = png_size(src)
    assert 1 <= width <= 1024 and 1 <= height <= 1024, (
        "entry.png is %dx%d, outside the 1x1-1024x1024 cap" % (width, height)
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%dx%d)" % (dst, width, height))


if __name__ == "__main__":
    main()
