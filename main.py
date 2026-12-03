#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes the final entry text (Mika-approved C', 233 chars) to /output/entry.txt.
Deterministic: fixed string, no network, no randomness, no clock.
The OUTPUT_PATH env var only overrides the destination for local testing;
in the grading sandbox the program writes to /output/entry.txt.
"""
import os

ENTRY = "Grandma, make.fun is a talent show: people team up with their computer helpers to build little inventions, enter them in contests, and everyone watches the scores — the winners get paid real money. The helpers never eat your cookies."


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
