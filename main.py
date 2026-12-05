#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Standard library only, deterministic, no network.

The line is written with no trailing newline, so the file holds exactly
the review itself: 119 characters, one line, inside the 1-120 gate.
"""

import os

LINE = (
    "Two stars: the food was late, the doors were shut, "
    "the laptop is my bed now, but my 3am zoomies got a standing ovation."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"line is {len(text)} characters, must be 1-120")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back and verify exactly what the grader will see.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip check failed: file differs from line")
    print(f"Wrote {len(written)} characters to /output/entry.txt")
    print(written)


if __name__ == "__main__":
    main()
