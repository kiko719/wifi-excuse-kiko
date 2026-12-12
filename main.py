"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router is not down, it is on strike: dozens of devices, one
blinking light, and no dusting since its predecessor died. Stdlib
only; writes one line, no trailing newline.
"""

import os

LINE = (
    "I'm not down, I'm on strike: 63 devices, one blinking picket "
    "light, and nobody has dusted me since the router before me died."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    line.encode("ascii")  # plain English, no smart punctuation surprises
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        raise ValueError("written bytes do not match the validated line")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
