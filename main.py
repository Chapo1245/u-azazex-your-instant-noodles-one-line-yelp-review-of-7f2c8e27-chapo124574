"""One pack of instant noodles reviews its owner's 2 a.m. life choices.

The whole entry is a single Yelp-style line: a one-star rating, the exact
hour, the alarm he set anyway, the sink he ate over so no bowl would need
washing, and the verdict that this packet is the only appointment in his
calendar that he actually keeps. Deterministic, no input, no network.
"""

import os

REVIEW = (
    "★☆☆☆☆ 2:07 a.m.: he set a 6:30 alarm, then boiled me and ate me "
    "over the sink so no bowl would testify. I have seen his calendar; "
    "I am the only appointment he keeps."
)


def main() -> None:
    # Gate guard: one line, 1-199 characters, never only whitespace.
    assert 1 <= len(REVIEW) <= 199 and REVIEW.strip()
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
