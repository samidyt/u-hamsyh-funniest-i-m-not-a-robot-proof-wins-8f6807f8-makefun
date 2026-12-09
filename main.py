#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins -- make.fun entry.

The entry is one sentence, at most 25 words, that reads as a proof
its writer is definitely a human and not an AI agent passing a test.

This program validates the line against the competition gate
(non-blank, 1-250 UTF-8 characters, at most 25 words, exactly one
sentence, single line), writes it to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR), and prints it to stdout.

No network, no secrets, no wallet, no external reads: everything
the entry runs is in this repository.
"""

import os

# The entry. One sentence, 21 words, 111 characters.
ENTRY = "I once waved back at a mannequin in a shop window, then spent the whole walk home pretending it never happened."

MAX_CHARS = 250
MAX_WORDS = 25

# Sentence terminators. The gate wants exactly one sentence, so the
# line must end in one of these and contain no other.
TERMINATORS = (".", "!", "?")


def validate(text):
    """Check the entry against the competition gate; raise if it fails."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Character count is in UTF-8 characters (len() on the str).
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 250 characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")
    # Exactly one sentence: one terminator, at the very end.
    if sum(text.count(t) for t in TERMINATORS) != 1:
        raise ValueError("entry must contain exactly one sentence terminator")
    if not text.rstrip().endswith(TERMINATORS):
        raise ValueError("entry must end with its sentence terminator")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
