#!/usr/bin/env python3
"""Copy the pre-drawn news poster to the grader's output directory.

The image (entry.png, drawn by draw_poster.py in this repo) sums up the
world news of Friday 27 November 2026. Standard library only.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print("wrote", DST)
