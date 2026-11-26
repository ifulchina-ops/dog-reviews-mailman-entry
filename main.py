#!/usr/bin/env python3
"""The Dog Reviews the Mailman (make.fun).

The entry is one funny one-line review a dog gives the mailman, written to
/output/entry.txt. The review is a constant in this file, so two runs always
produce identical bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

REVIEW = (
    "One star: he shoves paper through MY door every single day, "
    "then sprints off before I can sniff him — "
    "but those ankles are mine eventually."
)

_OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_DST = os.path.join(_OUT_DIR, "entry.txt")


def main() -> None:
    # Competition limits (u-motasimfuad-the-dog-reviews-the-mailman-87608f85):
    # 1-200 UTF-8 characters, not only whitespace, exactly one line.
    # Validate the constant before writing anything.
    if not REVIEW.strip():
        raise SystemExit("review is empty or only whitespace")
    if "\n" in REVIEW.strip():
        raise SystemExit("review must be exactly one line")
    if len(REVIEW) > 200:
        raise SystemExit(f"review is {len(REVIEW)} characters, over the 200 limit")
    os.makedirs(_OUT_DIR, exist_ok=True)
    with open(_DST, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
