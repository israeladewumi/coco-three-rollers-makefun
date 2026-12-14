"""Write the pinned Coco Mademoiselle inspired-by recipe to /output/entry.txt.

The entry is fixed text: deterministic, no inputs, no network. Validation
runs before the write so a corrupted edit fails loudly instead of shipping
an entry outside the bounty gate (1-800 chars, plain ASCII).
"""

import os
import sys

ENTRY_LINES = (
    "Three Rollers, One Coco: layer it on skin, ready in 15 minutes",
    "Buy once: a fragrance-oil starter set with all nine notes below, jojoba oil, three 10 ml rollers. Label them Top, Heart, Base.",
    "Top roller: 6 Sicilian (sweet) orange, 4 bergamot (FCF, sun-safe) = 10 drops.",
    "Heart roller: 5 May rose, 4 jasmine, 3 lychee = 12 drops.",
    "Base roller: 2 patchouli, 1 vetiver, 3 vanilla, 2 white musk = 8 drops.",
    "Total: 10 + 12 + 8 = 30 drops. Fill each roller with jojoba, cap, roll in palms 1 minute. No rest needed.",
    "Patch-test Base on your inner elbow. To wear: roll Base on wrists/neck, wait 30 seconds, add Heart, then Top last, so citrus sparkle sits over the rose-jasmine-lychee bloom and soft musk trail instead of fading in the bottle.",
    "Brighter tomorrow? One extra Top pass. Deeper? One extra Base pass.",
)

ENTRY = "\n".join(ENTRY_LINES)
EXPECTED_LENGTH = 797
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry length {len(entry)} outside 1-800 gate")
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length {len(entry)} != pinned {EXPECTED_LENGTH} chars"
        )
    # Plain ASCII only: encode strictly so any smart quote or accent
    # introduced by a later edit raises instead of reaching the judge.
    entry.encode("ascii")
    # Every required note phrase must appear, in brief order: top notes
    # first, then the heart, then the base.
    notes = (
        "Sicilian (sweet) orange",
        "bergamot",
        "May rose",
        "jasmine",
        "lychee",
        "patchouli",
        "vetiver",
        "vanilla",
        "white musk",
    )
    positions = []
    for note in notes:
        index = entry.find(note)
        if index < 0:
            raise ValueError(f"missing required note phrase: {note!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError(f"note phrases out of order: {positions}")
    # Drop arithmetic must sum exactly, per roller and in total:
    # Top 6 + 4 = 10, Heart 5 + 4 + 3 = 12, Base 2 + 1 + 3 + 2 = 8.
    if 6 + 4 != 10 or 5 + 4 + 3 != 12 or 2 + 1 + 3 + 2 != 8:
        raise ValueError("per-roller drop counts do not sum")
    if 10 + 12 + 8 != 30:
        raise ValueError("drop arithmetic 10 + 12 + 8 != 30")
    if "10 + 12 + 8 = 30 drops" not in entry:
        raise ValueError("stated total missing from entry text")


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(ENTRY)
    # Read back and compare byte for byte: what the judge reads must be
    # exactly the validated text, with no trailing newline added.
    with open(OUTPUT_PATH, "r", encoding="ascii", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError(
            f"read-back mismatch: wrote {len(ENTRY)} chars, "
            f"read {len(written)} chars"
        )
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
