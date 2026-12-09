#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins - make.fun entry (program/v1).

Writes one sentence (at most 25 words) to <output dir>/entry.txt as UTF-8.
The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to /output.
Python 3 standard library only.
"""
import os
import re
import sys

MAX_WORDS = 25

LINE = (
    "My boss caught me talking to the office printer like it owed me money, "
    "and I did not even stop."
)


def self_check(line: str) -> tuple:
    """Refuse to write anything that breaks the one-sentence, 25-word rule."""
    if not line or not line.strip():
        raise SystemExit("self-check failed: the line is empty")
    if line != line.strip():
        raise SystemExit("self-check failed: leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("self-check failed: the line spans more than one line")
    # A single sentence: exactly one terminator, and it is the last character.
    terminators = re.findall(r"[.!?]+", line)
    if len(terminators) != 1 or not line.endswith(terminators[0]):
        raise SystemExit("self-check failed: the line is not a single sentence")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"self-check failed: {len(words)} words, the limit is {MAX_WORDS}"
        )
    return len(words), len(line)


def main() -> int:
    words, chars = self_check(LINE)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Create the directory if it is missing; never change its mode or owner.
    os.makedirs(outdir, exist_ok=True)

    target = os.path.join(outdir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)  # no trailing newline

    # Permissions on the file only, so the grader can read it.
    os.chmod(target, 0o644)

    print(f"wrote {target}: {words} words, {chars} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
