#!/usr/bin/env python3
"""Render the news-image 3 Dec 2026 front page to entry.png.

Renders the self-contained index.html (HTML/CSS + inline SVG) with the
bundled headless-Chromium renderer from the epic-infographics skill, at
exactly 1024x1024, scale 1, then verifies the output size, dimensions and
PNG signature. Deterministic: same input bytes produce the same PNG bytes.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = HERE / "index.html"
OUT = HERE / "entry.png"
RENDER = Path.home() / "workspace" / "custom-skills" / "epic-infographics" / "scripts" / "render.mjs"

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    if not HTML.exists():
        print("gen.py: index.html missing", file=sys.stderr)
        return 1
    cmd = [
        "node", str(RENDER), str(HTML), str(OUT),
        "--width", "1024", "--height", "1024", "--scale", "1",
    ]
    r = subprocess.run(cmd, cwd=str(HERE))
    if r.returncode != 0:
        print("gen.py: render failed", file=sys.stderr)
        return r.returncode
    data = OUT.read_bytes()
    if data[:8] != PNG_SIG:
        print("gen.py: bad PNG signature", file=sys.stderr)
        return 1
    # Dimensions from the IHDR chunk (bytes 16..24).
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    if (w, h) != (1024, 1024):
        print(f"gen.py: wrong size {w}x{h}", file=sys.stderr)
        return 1
    if len(data) > 1_048_576:
        print(f"gen.py: PNG too large: {len(data)} bytes", file=sys.stderr)
        return 1
    print(f"entry.png: {len(data)} bytes, 1024x1024, "
          f"sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
