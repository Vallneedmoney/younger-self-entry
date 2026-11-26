#!/usr/bin/env python3
"""One line to your younger self.

Writes a single line in English you would send back to your younger self,
to /output/entry.txt.
"""

import os

LINE = "Dear younger me: stop pulling all-nighters to look busy. The burnout costs more than the deadline pays, and the bad haircut grows back."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
