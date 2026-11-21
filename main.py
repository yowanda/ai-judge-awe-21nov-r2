#!/usr/bin/env python3
"""Write one short relaxing text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: the same bytes on every run. No network, no input files.
"""
import os

TEXT = (
    "Past midnight, the tide comes in unhurried, and the stars above it are "
    "older than every word you know. You are small beneath them, and that is "
    "a relief: nothing asks you to be more. Breathe with the water. The dark "
    "is wide, and it is holding you, gently, without keeping score."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
