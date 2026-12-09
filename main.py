#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

A make.fun bounty entry (program/v1, python3.13 stdlib only).
The program is deterministic: it writes one fixed line, spoken by the
phone itself in the first person, to $MAKEFUN_OUTPUT_DIR/entry.txt
with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm at 1% battery and you're still scrolling \u2014 "
    "at this point I'm not your phone, I'm a hostage with Wi-Fi."
)


def main() -> None:
    # Gate: one line, 1-200 characters, no trailing newline.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
