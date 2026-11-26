#!/usr/bin/env python3
"""The Printer Apology — writes one apology line from an office printer."""

import os

APOLOGY = (
    "Sorry I ate your boarding pass, jammed on cheap paper, "
    "and printed your CV in pink — I forgive the swearing. Mostly."
)


def main() -> None:
    # The entry must stay a single line of at most 120 characters.
    line = APOLOGY.strip()
    assert "\n" not in line and len(line) <= 120, "entry must be one line, <= 120 chars"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
