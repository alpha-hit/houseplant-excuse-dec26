#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes the chosen entry line (200 characters max) to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = "You told the plant-sitter I was 'basically impossible to kill', so I took it as a challenge, and I would like it noted that I won."


def write_entry(text=ENTRY):
    assert 1 <= len(text) <= 200, "entry over the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
