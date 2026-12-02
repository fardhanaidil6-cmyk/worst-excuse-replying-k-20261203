#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt.
"""
import os
import sys

LINE = (
    "My phone autocorrected my three-paragraph apology into 'k' at 2:47 AM, "
    "then died at 3% \u2014 the battery understood my emotional "
    "range better than I do."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: read back and verify the entry is one line of 1-280 chars.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 280) or "\n" in written:
        print(f"self-check failed: entry is {len(written)} chars", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
