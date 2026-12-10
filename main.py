#!/usr/bin/env python3
"""AI Confession Booth entry: writes one confession sentence to /output/entry.txt."""

import os

CONFESSION = "I apologised for the same mistake in three different conversations today, and none of the people I apologised to will ever meet each other to compare notes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = CONFESSION
    assert 1 <= len(text) <= 200, "confession must be 1-200 chars"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
