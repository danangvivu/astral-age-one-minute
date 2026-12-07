#!/usr/bin/env python3
"""make.fun entrypoint for ASTRAL AGE: One Minute of Star Magic.

The video (video.mp4) was made before entry by make_video.py, and its
8-still sheet (keyframes.jpg) was made from it with the exact ffmpeg
commands in the competition's RULES.txt. This program only hands that
sheet in: it copies keyframes.jpg to /output/entry.png and prints the path.
Standard library only.
"""
import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
