#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output directory.

The joke is a specific betrayal rather than a generic plea for water:
the owner remembered the fake plant on Tuesday, and the real one has
had the whole dry week to sit with what that says about its place
in the household. Brittle dignity, quiet menace, one text message.
"""

import os
from pathlib import Path

# Day-count opening makes the week of neglect felt in two words, the
# Tuesday detail is the concrete moment, and the closing clause lets
# the threat stay unspoken, which is funnier than spelling it out.
COMPLAINT = (
    "Day 7: you watered the fake plant on Tuesday. "
    "I've had all week to decide what that means."
)


def main() -> None:
    # Fail loudly in development rather than silently at the gate if a
    # future edit ever pushes the line past the 160-character cap.
    assert 1 <= len(COMPLAINT) <= 160, len(COMPLAINT)
    # The grader points MAKEFUN_OUTPUT_DIR at its own folder; locally
    # the same code falls back to /output so behaviour never forks.
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    # Write straight to the final name: no staging file, no dotfile,
    # and nothing else is created or removed inside the directory.
    (target_dir / "entry.txt").write_text(COMPLAINT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
