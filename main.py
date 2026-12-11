# The Vacuum Charges Rent
# make.fun bounty: "The Robots Moved In: One-Line Joke Contest"
# Writes one single-line joke to /output/entry.txt.
#
# Gate: the entry must be non-empty UTF-8 text of 1 to 240 characters,
# and it must stay one tight single line. This program validates the
# line at runtime and fails loudly instead of writing a bad entry:
# an empty line says nothing, anything over 240 characters is no
# longer one tight line, a line break would break the single
# line the judge compares, double spaces would loosen the wording,
# and a joke without terminal punctuation would leave the laugh
# hanging instead of landing.
#
# The joke follows the winning shape: a concrete person (Frank, 57)
# and a specific everyday gadget (the robot vacuum), then two
# escalations after the takeover — rent, then fines, then the
# closing payoff: the shoes get evicted for loitering.

import os

JOKE = (
    "Frank, 57, let the robot vacuum take over the housework, "
    "and now it charges him rent for the hallway, fines him for "
    "every crumb, and has evicted his shoes for loitering."
)

MIN_LENGTH = 1
MAX_LENGTH = 240
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    """Check the joke against the bounty gate before writing it."""
    if len(text) < MIN_LENGTH:
        raise ValueError(
            "Entry must not be empty (got %d characters)." % len(text)
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "Entry is %d characters, over the %d-character one-line limit."
            % (len(text), MAX_LENGTH)
        )
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError(
            "Entry must stay one tight single line (no line breaks)."
        )
    if "  " in text:
        raise ValueError(
            "Entry must not contain double spaces (tight wording only)."
        )
    if text[-1] not in ".!?":
        raise ValueError(
            "Entry must end with terminal punctuation so the laugh lands."
        )


def write_entry(text):
    """Validate the joke, write it to /output/entry.txt, return its length."""
    validate_entry(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def main():
    length = write_entry(JOKE)
    print("Wrote %d characters to %s" % (length, OUTPUT_FILE))


if __name__ == "__main__":
    main()
