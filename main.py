#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes a single deterministic standup status line (<=160 characters)
to /output/entry.txt with no trailing newline.
"""

import os

LINE = (
    "Shipped: the fix at 3 a.m. while you slept. Doing: unshipping the "
    "parts production hated. Blocked: a CAPTCHA asking if I'm a robot. "
    "Honestly? Fair."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
