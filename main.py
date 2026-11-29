#!/usr/bin/env python3
"""Deliver the finished front page to the grading harness.

The artwork is drawn at build time by render.py (Pillow) and shipped in
this repository as entry.png. This entrypoint uses only the standard
library, so it runs in the sandbox with nothing installed: it copies
entry.png into the output directory and only reports success when the
copy's SHA-256 matches the shipped file.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(HERE, "entry.png")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SHIPPED, target)
    if digest(SHIPPED) != digest(target):
        sys.stderr.write("entry.png copy failed its digest check\n")
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), digest(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
