#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Prints a single-line programmer horoscope to stdout and writes the
same line to the make.fun output file. Standard library only and fully
deterministic: no network, no randomness, no clock reads, and no
environment reads except the documented MAKEFUN_OUTPUT_DIR override
for the output location.
"""

import os
import sys


HOROSCOPE = (
    "Your horoscope today: Mercury is in retrograde, so your code will run "
    "flawlessly on your machine, fail in production, and be declared "
    "'working as intended' by Monday."
)


def output_path():
    """Return the entry file path.

    Uses $MAKEFUN_OUTPUT_DIR when the harness sets it, otherwise the
    standard /output directory.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    """Print the horoscope, then write the same line to entry.txt."""
    # Print first: the server working directory may be read-only, so
    # stdout is the primary channel and the file write is best-effort.
    print(HOROSCOPE, flush=True)
    try:
        path = output_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(HOROSCOPE + "\n")
    except OSError:
        # A failed file write must never fail the run; stdout already
        # carries the entry.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
