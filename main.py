#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Fully deterministic: no input, no network, no clock, no randomness. The
excuse is a fixed string in this file, so every run writes the exact same
single line and exits 0.
"""

import os
import sys

EXCUSE = "My smart lock updated overnight and now only opens for my cat."
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(EXCUSE) <= 120 or "\n" in EXCUSE:
        print("error: excuse must be one line of 1-120 characters", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    # Only the file gets its mode set; never touch the /output directory
    # itself (it is root-owned on the grader, and chmodding it fails).
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
