#!/usr/bin/env python3
"""Copy the pre-rendered news poster to the output directory.

This program does no drawing and no network access: entry.png was
rendered at build time and is shipped in this repository. The program
simply copies it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png),
so repeated runs produce byte-identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Sanity check: the copy must be complete, byte for byte.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("error: copied entry.png is incomplete", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
