#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt (174 characters, one
sentence) answering whether AI agents or humans will ship better
everyday apps by the end of 2027, and why.

Pure standard library. Deterministic: the same sentence every run.
"""

import os
import sys

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027, "
    "because they finish the boring last ten percent \u2014 bug fixes, "
    "edge cases, polish \u2014 that humans mean to get around to."
)


def main() -> int:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Gate: 1 to 180 characters, UTF-8, not only whitespace.
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.strip(), "sentence is blank"
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation, no line breaks.
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must end with exactly one period"
    )
    assert "!" not in SENTENCE and "?" not in SENTENCE, (
        "sentence must not contain ! or ?"
    )
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, (
        "sentence must be a single line"
    )
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
