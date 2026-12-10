#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes one developer horror story, a single sentence of 200
characters or fewer, to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when that variable is set, for local runs).

Deterministic: the same bytes on every run. Standard library only.
"""
import os

STORY = (
    "On Friday night I typed rm -rf in the wrong terminal and watched "
    "the only copy of the production database vanish with no backup to "
    "bring it back."
)


def main() -> None:
    # The gate refuses anything outside 1..200 characters, so fail loudly
    # here instead of writing an entry the scorer would score 0.
    assert 1 <= len(STORY) <= 200, "story must be 1..200 characters"
    assert STORY.count(".") == 1 and STORY.endswith("."), "story must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the sentence: no trailing newline, so the file is
    # the story and nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    # The grader reads outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
