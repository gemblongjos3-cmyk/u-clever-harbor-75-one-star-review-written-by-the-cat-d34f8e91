"""Entry for make.fun's "One-Star Review, Written by the Cat" bounty.

Tiga detail kucing konkret dalam satu napas, penutup 'Would not sit again' paling mendarat sebagai review sungguhan.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from 6 scored candidates — see SCORECARD.md for the panel.
ENTRY = """One star. My lap is booked for calls, my box is ignored, and the keyboard types without me. Would not sit again."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry."""
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
