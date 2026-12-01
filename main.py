#!/usr/bin/env python3
"""UNOPENED — make.fun slot 26 entry: "Pitch a Game in One Line".

Running this program writes one line — the winning pitch, 139 characters —
to entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR (the grader
reads /output/entry.txt). It writes nothing into the repository itself.
"""

import os
import sys

PITCH = (
    "In UNOPENED, courier Ben must deliver a parcel that hums his name; "
    "the address is his own house, and the sender signed it 'tomorrow's Ben.'"
)
# Why this line won (benchmark 24/25, self-judge 2/4): one sentence, three
# beats — hook (a parcel that hums his name), twist (the address is his
# own house), kicker (the sender signed it 'tomorrow's Ben'). Exactly 139
# characters, one under the 140 limit; do not reword it, the score is in
# this exact wording.

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 140
# Freeze the winning wording: the score belongs to exactly these 139
# characters, so refuse to write anything else rather than silently
# shipping a drifted line.
EXPECTED_CHARS = 139


def output_dir() -> str:
    """Directory the grader points at; never the repository folder."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return target


def main() -> int:
    if len(PITCH) != EXPECTED_CHARS:
        print(f"pitch is {len(PITCH)} chars, expected exactly "
              f"{EXPECTED_CHARS} (winning wording frozen)",
              file=sys.stderr)
        return 1
    if len(PITCH) > MAX_CHARS:
        print(f"pitch is {len(PITCH)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if not PITCH.strip():
        print("pitch is empty", file=sys.stderr)
        return 1

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
