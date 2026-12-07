#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open.

Writes a single line, at most 140 characters, forecasting how chaotic the
2027 economic crisis will be, to /output/entry.txt.
"""
import os

ENTRY = (
    "By March 2027 a loaf costs $9, rent is paid in loyalty points, and your boss "
    "announces the layoffs as 'a growth opportunity' over pizza."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
