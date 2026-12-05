#!/usr/bin/env python3
"""News-image entry: copy the rendered front page to the output directory.

Stdlib only (os + shutil). The poster itself is drawn at build time by
render.py with Pillow and shipped in this repo as entry.png; this program
just places that exact file at the path the grader reads.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError("entry.png missing next to main.py: " + SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
