"""Entry for make.fun's "One-Star Review, Written by the Cat" bounty.

Tiga detail kucing konkret dalam satu napas, penutup 'Would not sit again' paling mendarat sebagai review sungguhan.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from scored candidates — see SCORECARD.md for the panel.
ENTRY = 'One star. My lap is booked for calls, my box is ignored, and the keyboard types without me. Would not sit again.'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel pick (9,0/10): Tiga detail kucing konkret dalam satu napas; penutup 'Would not sit again' paling review-bintang-satu.
    See SCORECARD.md for the full panel.
    """
    return 'One star. My lap is booked for calls, my box is ignored, and the keyboard types without me. Would not sit again.'


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
