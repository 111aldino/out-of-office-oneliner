#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Out of office until Monday. My phone is in a drawer and my inbox "
    "is on its own now \u2014 good luck to us both."
)


def main() -> None:
    # The gate allows 1-120 UTF-8 characters, one line, not only whitespace.
    # Fail loudly here rather than shipping an entry the scorer would void.
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-120")
    if ENTRY.strip() == "" or "\n" in ENTRY:
        raise SystemExit("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
