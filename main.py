#!/usr/bin/env python3
"""news-image-20261206: copy the pre-rendered poster to the output dir.

Standard library only (os, shutil). The poster was rendered in advance
with PIL in the build session; this entrypoint only copies it, so the run
is deterministic and needs no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
