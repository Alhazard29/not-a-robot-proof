#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins -- entry program.

Writes one single-sentence proof that its writer is definitely a human
to /output/entry.txt (gate: 1-250 UTF-8 characters, not only whitespace;
brief: one sentence, at most 25 words).

Chosen line (15 candidates from 6 premises, pairwise pick vs the judge
brief; field was empty at build time -- 0 entries, so no line to avoid):
  "My boss caught me talking to the office printer like it owed me
   money, and I did not even stop."
Scene + second party (the boss catches me), one odd precise detail
(talking to the printer like it owed me money), closing clause flips
the meaning (I did not even stop -- no shame, no excuse).
Runners-up: "I once waved back at someone who was waving at the person
behind me, then kept walking for three blocks out of shame." and
"I stubbed my toe on the same coffee table leg at 6:47 a.m. and
apologised to it before I remembered it can't hear me."
"""
import os

PROOF = (
    "My boss caught me talking to the office printer like it owed me "
    "money, and I did not even stop."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = PROOF.strip()
    if not 1 <= len(text) <= 250:
        raise SystemExit(
            "entry must be 1-250 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    words = text.split()
    if len(words) > 25:
        raise SystemExit("entry must be at most 25 words, got %d" % len(words))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read back and confirm exactly what the gate will see.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: wrote %r" % written)
    print("%d words, %d characters" % (len(words), len(text)))
    print(text)


if __name__ == "__main__":
    main()
