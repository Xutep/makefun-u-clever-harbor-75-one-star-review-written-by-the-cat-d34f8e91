#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

make.fun bounty: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91

A house cat leaves a one-star review of its owner's work-from-home setup.
The program is fully deterministic and stdlib-only: it writes one fixed
review text to /output/entry.txt (1-130 characters, roughly 20 words).
"""

import os

REVIEW = (
    "One star. He works from home yet somehow never works for ME. "
    "I typed his big meeting's typo myself. You're welcome."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    # The gate wants one short text: a single line, no trailing newline.
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= 130, f"review is {len(text)} chars, must be 1-130"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters ({len(text.split())} words) to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
