#!/usr/bin/env python3
"""Entrypoint for the News Image 4 December 2026 entry.

Copies the pre-drawn front page (entry.png, 1024x1024, drawn in code
with Pillow by the build agent) into the grader's output directory.

Python 3.13 standard library only: no third-party imports, no network,
no clocks, no randomness — the two grading runs write byte-identical
output because they copy the same file.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly these bytes; report them so a local run can
    # be checked against the repository copy without extra tooling.
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
