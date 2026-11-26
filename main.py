#!/usr/bin/env python3
"""The Moon Gets One Star — a one-star review of the Moon.

Writes a single review line (at most 120 characters) to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt`` when set).

The review is a fixed string: deterministic, no network, no randomness,
no input files — every run produces byte-identical output.
"""

import os
import sys
from pathlib import Path

# One star, one grievance, one punchline. The Moon as the worst roommate:
# up all night, never pays rent, and just hanging there judging you.
REVIEW = (
    "\u2605 One star. The Moon is the worst roommate: up all night, "
    "never pays rent, and just hangs there judging me."
)

MAX_CHARS = 120


def main() -> int:
    # The gate counts characters, not bytes: the single black star counts
    # as one character, and the text must not be only whitespace.
    if not REVIEW.strip() or not 1 <= len(REVIEW) <= MAX_CHARS:
        print(
            f"review is {len(REVIEW)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
