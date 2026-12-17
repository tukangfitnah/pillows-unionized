#!/usr/bin/env python3
"""Write the one-line pillow text entry to /output/entry.txt.

Intent: the joke lands on the final word -- after thousands of nights
under one skull and one timed drool flood, the pillows do not complain,
they organize. Lowercase keeps it reading like a real midnight text.
"""

import os
from pathlib import Path

ENTRY = (
    "after 4,000 nights under your skull and tonight's 11:47 drool flood, "
    "the pillows voted: we unionized."
)


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not ENTRY.endswith("."):
        raise ValueError("entry must end with a period")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
