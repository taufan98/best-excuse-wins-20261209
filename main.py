#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The comic beat: a blameless setup ("I finished it on time") undercut by
an absurd, specific twist — the laptop, not the author, moved the
deadline. The blame lands on autocorrect, which is both relatable and
impossible to argue with.
"""

import os

# The line is assembled from two named parts so each half of the joke
# can be read (and tuned) on its own. Together they form exactly one
# sentence: setup, twist, full stop.
_SETUP = "I finished it on time"
_TWIST = "then my laptop autocorrected the deadline to next week"

ENTRY = f"{_SETUP}, {_TWIST}."


def _validate(entry: str) -> None:
    """Guard the kit gate before anything is written to disk."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
