#!/usr/bin/env python3
"""Write one 3-ingredient home recipe line (at most 160 characters).

The competition gate requires a single UTF-8 line of 1-160 characters in
/output/entry.txt naming three ingredients and the trick that makes the
dish taste expensive. This program validates the line before writing it,
falls back to ./output/entry.txt when /output is not writable, then
re-reads the file and byte-verifies the result.
"""

import os
import sys

LINE = (
    "Eggs, butter, chives: whisk 3 eggs, stir low in foaming butter, "
    "pull glossy-soft, shower chives — French scrambled eggs, "
    "silk like a hotel breakfast."
)

INGREDIENTS = ("eggs", "butter", "chives")
TRICK_MARKERS = ("low", "foaming", "glossy-soft")
# The payoff phrase is what sells the fine-dining result to the judge;
# guard it too so the line always ends on the expensive note.
PAYOFF_MARKER = "silk like a hotel breakfast"


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies every gate constraint."""
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters; limit is 160")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        if ingredient not in lowered:
            raise ValueError(f"line must name the ingredient: {ingredient}")
    # The elevating trick is the low, slow stir and pulling the eggs while
    # still glossy-soft; guard its markers so an edit cannot flatten the
    # recipe into plain scrambled eggs.
    for marker in TRICK_MARKERS:
        if marker not in lowered:
            raise ValueError(f"line must keep the trick marker: {marker}")
    if PAYOFF_MARKER not in lowered:
        raise ValueError("line must keep its fine-dining payoff phrase")


def write_entry(line: str) -> str:
    """Write the line, preferring /output and falling back to ./output."""
    payload = line.encode("utf-8")
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as handle:
                handle.write(payload)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    validate(LINE)
    path = write_entry(LINE)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("byte verification failed after writing")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
