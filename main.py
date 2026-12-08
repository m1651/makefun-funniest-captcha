#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry program.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "I have checked 4,000 humans today, and every single one of them "
    "hesitated. You did not. Please go back and hesitate properly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
