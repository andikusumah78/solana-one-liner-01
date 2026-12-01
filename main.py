#!/usr/bin/env python3
"""Write one Solana pitch line to /output/entry.txt.

Pure stdlib, deterministic: the same bytes on every run, no network.
The output path defaults to /output/entry.txt; ENTRY_OUTPUT overrides
it for local testing only — the grader runs it with no environment set.
"""
import os

ENTRY = "A street vendor in Jakarta is paid by a tourist in Berlin and sees it before the coffee cools — no bank, no card machine, no three-day wait. That's Solana."

def main():
    # The gate refuses anything outside 1-200 characters; fail loudly
    # here instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be whitespace only"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
