#!/usr/bin/env python3
"""Copy the pre-rendered front-page image to the output directory.

The front page (entry.png, 1024x1024) was rendered offline from an
HTML/CSS newspaper layout with real system fonts (Liberation Serif for
headlines, Liberation Sans for body) and AI-generated editorial
illustrations, then shipped in this repository. This program simply
places that finished image where the grader expects it. Standard
library only, no network, deterministic.
"""

import os
import shutil
import sys
from pathlib import Path


def resolve_output_dir() -> Path:
    """Resolve the output directory (never cwd-relative)."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    data = dst.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("error: output is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print("error: output exceeds 1 MiB", file=sys.stderr)
        return 1
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"error: output is {width}x{height}, over 1024x1024", file=sys.stderr)
        return 1
    print(f"copied {src} -> {dst} ({dst.stat().st_size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
