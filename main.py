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
    # Runtime validation (revision pass): the scored text must stay within
    # the gate — 1 to 280 Unicode code points, not only whitespace.
    # The text itself is unchanged; this only fails loudly if the gate
    # would fail, instead of silently writing an invalid entry.
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit(
            f"invalid entry text: {len(TEXT)} code points, must be 1-280"
        )
    if not TEXT.strip():
        raise SystemExit("invalid entry text: blank or only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Determinism guard: build the exact bytes once, write them, then
    # re-read and verify the file on disk matches byte for byte.
    payload = (TEXT + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)
    with open(path, "rb") as f:
        if f.read() != payload:
            raise SystemExit("determinism guard failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
