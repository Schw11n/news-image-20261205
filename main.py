#!/usr/bin/env python3
"""Sum up 5 December 2026 world news in one image.

Standard library only: copies the front-page image held in this
repository (entry.png) to /output/entry.png. The image itself was
drawn by generate_image.py (run locally with Pillow): a newspaper
front page for Saturday 5 December 2026 - the Fujian tunnel fire as
lead story, plus the F-16 crash over the Strait of Hormuz, the Kyiv
missile strike, the Reko Diq mine attack, the Sarov nuclear-centre
blast, and a markets strip, every story sourced and dated on the page.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys


def picture_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    return w, h


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = os.path.getsize(src)
    dims = picture_size(src)
    if size > 1048576:
        print(f"entry.png is {size} bytes (max 1048576)", file=sys.stderr)
        return 1
    if dims is None or dims[0] > 1024 or dims[1] > 1024:
        print(f"entry.png is {dims} pixels (max 1024x1024)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(dst)


if __name__ == "__main__":
    raise SystemExit(main())
