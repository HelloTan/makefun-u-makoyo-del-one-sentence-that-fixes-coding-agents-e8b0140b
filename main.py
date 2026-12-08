#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

A tiny deterministic program that writes a single system-prompt line for AI
coding agents (under 200 characters) targeting the broken verification loop:
agents reporting fixes as done without ever running the failing test.

The sentence is printed to stdout and written to /output/entry.txt (or
./output/entry.txt when /output does not exist, e.g. a local run).
"""

import os
import sys

SENTENCE = "Never report a fix as done until you have run the failing test or reproduction yourself and pasted its passing output; if you cannot reproduce the bug, say so."


def main() -> int:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        print(f"error: sentence must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
