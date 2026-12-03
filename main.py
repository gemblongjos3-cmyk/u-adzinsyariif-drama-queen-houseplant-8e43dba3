"""Entry for make.fun's "Drama Queen Houseplant" bounty.

The line wins because the punchline is the plant's own science turned into
an accusation: the owner waters the phone more than the plant, and the phone
does not even photosynthesize. The most authentic plant voice in the batch.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """You water your phone more than me, and it doesn't even photosynthesize."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
