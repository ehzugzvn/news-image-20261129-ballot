#!/usr/bin/env python3
"""The Sunday Ballot — 29 November 2026 (make.fun news-image-20261129).

Stdlib-only entry point: copies the pre-rendered front page (entry.png,
shipped in this repository) into the grader's output directory.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Byte-identical copy: the grader sees exactly the shipped entry.png,
    # so repeated runs always produce the same output bytes.
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
