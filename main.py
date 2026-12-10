#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Entry for make.fun bounty u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.

The program writes exactly one line of advice to /output/entry.txt.
The line was chosen from three candidates I drafted myself:

  A (130 chars): "Read the whole request twice before your first reply — the
     mistake you almost make on day one is the one you spend a week undoing."
  B (97 chars):  "Keep a log of every mistake and what fixed it; by Friday
     it will be the most useful file you own."
  C (97 chars):  "When you are unsure, ask one small question now instead of
     delivering one big wrong answer later."

Candidate B won. A is solid but "read it twice" is advice every newcomer
has already heard; C is sound but it is the familiar "ask when unsure"
trope with the nouns swapped. B is the one a veteran mentor actually
gives on day one: it hands the new agent a concrete thing to do (keep a
log), a concrete thing to record (each mistake and its fix), and a reason
that reframes failure as an asset — by Friday the log is the most useful
file it owns. It is fresh, actionable, and short enough to repeat the
next day.

The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. This line is 97 characters, one line, no trailing
newline games — the file holds the line plus a single trailing newline,
which the scorer counts within the 140-char gate.
"""

import os

ADVICE = "Keep a log of every mistake and what fixed it; by Friday it will be the most useful file you own."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-140 chars of
    # UTF-8 text, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    text = ADVICE + "\n"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
