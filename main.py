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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
