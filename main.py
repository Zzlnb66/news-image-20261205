#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205: "Sum up 5 December's world
news in one image."

The picture beside this program (entry.png) is a one-page newspaper-style
infographic of the world news of Saturday 5 December 2026, drawn
programmatically for this competition. This program's whole job is to put
that picture where the grader reads it: $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). Standard library only, no network, and the
same bytes come out on every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    src = HERE / "entry.png"
    if not src.is_file():
        raise SystemExit("entry.png is missing beside main.py")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    if dst.stat().st_size != src.stat().st_size:
        raise SystemExit("copied entry.png does not match the original")


if __name__ == "__main__":
    main()
