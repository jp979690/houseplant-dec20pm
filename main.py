#!/usr/bin/env python3
"""One line: a houseplant that has given up on the watering schedule speaks."""
import os

TEXT = "Water me or don't, honestly - I've made peace with the windowsill, and the dust and I are in a committed relationship now."

# The gate allows at most 160 characters including the final newline,
# and the line itself must stay on one line with no explanation around it.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
