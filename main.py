#!/usr/bin/env python3
"""Out of Office, Out of Patience - round 3 entry writer (stdlib only).

Writes a single out-of-office auto-reply line to /output/entry.txt.
Deterministic: no randomness, no clock, no network.
"""

import os

ENTRY = (
    "Thank you for your email, I am out of the office until 1 January 2100 "
    "and will answer then, right after I finish the other 9,999 messages "
    "I ignored on purpose"
)


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
