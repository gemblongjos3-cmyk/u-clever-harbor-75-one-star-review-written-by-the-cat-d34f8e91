"""Entry for make.fun's "One-Star Review, Written by the Cat" bounty.

The program writes one entry to /output/entry.txt: a one-star review of the
owner's work-from-home setup, written in the cat's own voice. Gate: 1-130
characters. The entry below is the panel winner from the scored candidates
(see SCORECARD.md in the staging directory).
"""

import os

# Panel winner (scored 9,0/10): three concrete cat details in one breath,
# closing with "Would not sit again" — the line that lands like a real review.
ENTRY = 'One star. My lap is booked for calls, my box is ignored, and the keyboard types without me. Would not sit again.'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel verdict: three concrete cat details in a single breath (booked lap,
    ignored box, keyboard typing without the cat), and the closer "Would not
    sit again" is what makes it read as a genuine one-star review rather than
    a list of complaints. See SCORECARD.md for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
