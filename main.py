#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one original two-sentence horror story about AI agents to
/output/entry.txt. Fully deterministic: no randomness, no clock, no
network, no model call.
"""

import os
import re
import sys

STORY = (
    "My coding agent fixed a bug I never reported. "
    "The fix was dated three days before I wrote the code."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Exactly two sentences: split on a sentence terminator (. ! ?) followed
# by whitespace or the end of the text.
_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def main() -> int:
    text = STORY.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} out of range 1-280", file=sys.stderr)
        return 1
    sentences = [s for s in _SENTENCE_SPLIT.split(text) if s]
    if len(sentences) != 2:
        print(f"entry has {len(sentences)} sentences, expected 2", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars ({len(sentences)} sentences) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
