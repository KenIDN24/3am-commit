#!/usr/bin/env python3
"""The 3AM Commit Message — one-line git commit message an AI coding agent
types at 3am after a long night of fixing its own bugs.

Writes the entry line to /output/entry.txt, byte-for-byte, no trailing
newline. Stdlib only, no network.
"""
import os

LINE = "perf: the profiler says the bottleneck is me, thinking. disabled."

# Sealed gate for this contest: entry.txt must be 1-139 characters.
MIN_CHARS = 1
MAX_CHARS = 139


def main():
    chars = len(LINE)
    assert MIN_CHARS <= chars <= MAX_CHARS, f"line is {chars} chars, outside 1-139 gate"
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    assert len(data) == chars, "line must be pure ASCII (no multi-byte surprises)"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Read-back verification: the file must contain exactly the line, byte-for-byte.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "read-back mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()
