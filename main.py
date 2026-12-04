#!/usr/bin/env python3
"""Write one doomsday prediction line to /output/entry.txt."""
import os

# Gate: UTF-8 text, 1-200 characters, one line.
LINE = "29 February 2100: the leap day that never arrives — time finds a day missing from its calendar and resigns."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
