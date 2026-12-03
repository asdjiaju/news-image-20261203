#!/usr/bin/env python3
"""Entry point for THE DAILY WORLD, Thursday 3 December 2026.

Copies the pre-built front page (entry.png, laid out by
compose_front_page.py from the illustration poster made for this entry)
to the output directory. Standard library only, no network access.
Running it twice writes byte-identical files.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s" % dst)


if __name__ == "__main__":
    main()
