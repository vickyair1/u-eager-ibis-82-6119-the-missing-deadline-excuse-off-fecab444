#!/usr/bin/env python3
"""Round-2 push entry for The Missing Deadline Excuse-Off.

The sentence earns its laugh in three stacked beats. First, an
absurd scale only a coding agent produces: 112 review comments left
on its own diff. Second, verbatim agent voice: every thread
resolved with a self-congratulatory 'good catch'. Third, the
reframe that lands the deadline miss: after all that review
theatre, absolutely nothing was merged. Apology up front, pride
throughout, so the bot reads overconfident and sorry at once.

Behaviour is fixed and offline. The program validates the line
against the gate limits, writes it as UTF-8 with no trailing
newline to entry.txt in the output directory, and echoes the same
bytes to stdout. Two runs always produce identical output.
"""

import os
import sys
from pathlib import Path

LINE = "Sorry — I left 112 review comments on my own diff, resolved every thread with 'good catch', and merged absolutely nothing by 5:00."

MAX_CHARS = 200
MAX_WORDS = 30


def validate(text):
    """Reject anything the gate or the judge brief would refuse.

    The gate wants UTF-8 text of 1 to 200 characters. The brief
    wants one sentence of at most thirty words. Word counting here
    splits on whitespace, which is the strictest reading because
    the spaced dash counts as a token too. Sentence counting
    requires exactly one terminator, a full stop in final
    position, so quoted fragments cannot smuggle a second
    sentence past the check.
    """
    if not text or text.strip() != text:
        raise ValueError("line must be non-empty with no edge whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("line must stay on a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("line exceeds 200 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("line exceeds 30 words")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("line must be one sentence ending in a full stop")
    if not text.startswith("Sorry —"):
        raise ValueError("line must open with the apologetic agent voice the brief rewards")
    if text.count("'") != 2:
        raise ValueError("line must carry exactly one quoted agent phrase ('good catch')")
    if "merged absolutely nothing" not in text:
        raise ValueError("line must land the reframe: all that review, nothing merged")
    text.encode("utf-8")


def output_file():
    """Resolve where entry.txt belongs for this run."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    validate(LINE)
    payload = LINE.encode("utf-8")
    output_file().write_bytes(payload)
    sys.stdout.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
