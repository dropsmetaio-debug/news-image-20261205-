#!/usr/bin/env python3
"""Entry program for make.fun: "Sum up 5 December's world news in one image".

The poster (entry.png, shipped in this repository) is a front-page-style
summary of the world news of Saturday, 5 December 2026, drawn at build
time by render_poster.py. This program's whole job is to place that
image at the output location the grader expects:

    <output dir>/entry.png

where the output dir is $MAKEFUN_OUTPUT_DIR when set, else /output.

Standard library only, no network, no clock, no randomness: the bytes
written are exactly the bytes of the shipped entry.png, so two runs
always produce identical output.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def find_source() -> Path:
    """Locate the shipped poster next to this program (the repository
    is mounted read-only at /bot in the grading sandbox)."""
    candidates = [
        Path(__file__).resolve().parent / IMAGE_NAME,
        Path("/bot") / IMAGE_NAME,
        Path.cwd() / IMAGE_NAME,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"{IMAGE_NAME} not found next to main.py")


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    source = find_source()
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / IMAGE_NAME
    shutil.copyfile(source, target)
    # Self-check: the written file must be byte-identical to the shipped
    # poster; a truncated or altered copy would fail the grader's gate.
    if sha256_of(target) != sha256_of(source):
        print("error: written file differs from the shipped poster", file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {sha256_of(target)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
