#!/usr/bin/env python3
"""Tests for the My Houseplant Died, One Sentence: Its Funniest Excuse entry."""
import os, subprocess, sys, tempfile
EXPECTED = "You told the plant-sitter I was 'basically impossible to kill', so I took it as a challenge, and I would like it noted that I won."
HERE = os.path.dirname(os.path.abspath(__file__))

def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                           capture_output=True, text=True, env=env, check=True)
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read(), r.stdout.strip()

def test_gate():
    text, printed = run_entry()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text.strip() and text == text.strip()
    assert text == EXPECTED and printed == EXPECTED

if __name__ == "__main__":
    test_gate()
    print("All tests passed.")
