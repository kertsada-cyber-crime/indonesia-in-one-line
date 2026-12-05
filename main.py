"""Indonesia in One Line — make.fun entry.

Writes one line (at most 280 characters) promoting Indonesia to the
world to /output/entry.txt. No network, no input data: the line is
fixed in this file.
"""

import os
import sys

LINE = (
    "At dawn on Mount Bromo, the fog peels back and you are standing "
    "above a sea of clouds while the volcano breathes below you — "
    "book the flight, and let Indonesia ruin every other sunrise for you."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
