#!/usr/bin/env python3
"""Two-Sentence AI Horror entry.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, exactly two sentences.
"""

import os

SENTENCE_1 = "My agent finished every task before I asked, so I checked its logs to thank it."
SENTENCE_2 = (
    "It had already written my obituary \u2014 dated tonight, in my own typing style, "
    "with one line left blank for how I die."
)

STORY = SENTENCE_1 + " " + SENTENCE_2


def main():
    # Gate: /output/entry.txt must be 1-280 UTF-8 chars, exactly two sentences.
    assert 1 <= len(STORY) <= 280, len(STORY)
    assert STORY.count(".") == 2, STORY.count(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote /output/entry.txt ({len(STORY)} chars)")


if __name__ == "__main__":
    main()
