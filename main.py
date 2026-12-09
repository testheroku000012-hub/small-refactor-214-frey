#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun bounty entry.

Writes a single commit-message line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Stdlib only,
fully deterministic: same bytes on every run.
"""

import os

# The joke: every refactor PR swears "no behavior change" — here the
# claim survives, but after 214 files the behavior had to be told.
ENTRY_LINE = (
    "refactor: no behavior change; 214 files changed, "
    "and behavior has been notified"
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
