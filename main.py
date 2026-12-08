#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = "Select all images containing a bus. There is no bus. There was never a bus."


def main() -> None:
    line = LINE.strip()
    assert line, "entry line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
