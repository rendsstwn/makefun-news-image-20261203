#!/usr/bin/env python3
"""Copy-only entrypoint for the make.fun news-image 3 Dec 2026 entry.

Reads the pre-rendered entry.png bundled next to this file, checks its
PNG signature, and writes it to $MAKEFUN_OUTPUT_DIR (or /output if unset).
Python standard library only. No rendering happens here, and the output
directory is never deleted or emptied: in the grader /output is a mount.
The written copy is verified against the bundled file's sha256.
"""
import hashlib
import os
import sys
from pathlib import Path

PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    try:
        data = src.read_bytes()
    except OSError as exc:
        print(f"main.py: cannot read bundled entry.png: {exc}", file=sys.stderr)
        return 1
    if data[:8] != PNG_SIG:
        print("main.py: bundled entry.png has a bad PNG signature", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"main.py: cannot create output dir {out_dir}: {exc}", file=sys.stderr)
        return 1
    dest = out_dir / "entry.png"
    try:
        dest.write_bytes(data)
    except OSError as exc:
        print(f"main.py: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        written = dest.read_bytes()
    except OSError as exc:
        print(f"main.py: cannot re-read {dest}: {exc}", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("main.py: sha256 mismatch on written copy", file=sys.stderr)
        return 1
    print(f"main.py: wrote {dest} ({len(data)} bytes, "
          f"sha256={hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
