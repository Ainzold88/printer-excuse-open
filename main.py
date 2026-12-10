#!/usr/bin/env python3
"""The Printer Excuse Open — one-line excuse for a printer that dies
exactly when the deadline is on the line.

Writes a single excuse line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when set, for local testing). Deterministic, stdlib only, no network,
no randomness, no clock.

Revision note: the em dash in the entry keeps it one spoken line — the
punchline lands on the empty paper tray, so no second beat is needed.
"""

import os

ENTRY = (
    "The printer ate my report, printed 47 copies of page one, "
    "then died \u2014 but on the bright side, the paper tray is "
    "finally empty."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
