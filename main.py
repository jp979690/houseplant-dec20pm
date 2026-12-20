#!/usr/bin/env python3
"""Emit the houseplant's one resigned line to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Water me or don't, honestly - I've made peace with the windowsill, "
    "and the dust and I are in a committed relationship now."
)
MAX_CHARS = 160


def render() -> str:
    """Return the entry text, newline included, after checking the gate.

    The judge reads exactly this file, so no explanation or code fence
    may surround the plant's line.
    """
    assert "\n" not in LINE, "the entry must stay on a single line"
    assert len(LINE) + 1 <= MAX_CHARS, "the entry is over the character gate"
    return LINE + "\n"


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
