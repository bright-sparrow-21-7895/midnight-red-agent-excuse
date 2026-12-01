"""Midnight Red Build entry for make.fun.

Writes one single line, the excuse an AI coding agent gives
when the build is still red at midnight, to /output.
The text is UTF-8 with no trailing newline.
Run with: python3 main.py
"""

import os

ENTRY = "The build is not failing, it is succeeding at finding 47 creative new ways to say no — I just need to teach it to say yes in production."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
