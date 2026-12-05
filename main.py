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
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
