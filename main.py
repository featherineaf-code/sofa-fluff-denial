#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Writes the picture (a golden retriever sitting proudly amid exploded
sofa cushion fluff, pretending nothing happened) to /output/entry.png.
The gate accepts a whole PNG or JPEG, at most 1 MiB, 1024x1024.
"""
import os
import shutil
import sys

MAX_BYTES = 1_048_576


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"picture is {size} bytes, over the 1 MiB gate cap")
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
