#!/usr/bin/env python3
"""Write a one-line Yelp-style review by a game character about its player."""

import os
import sys
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ He hoards 99 health potions, dies to a tutorial slime, "
    "then blames my hitbox — would not be controlled again."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry does not match the intended entry")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
