#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

The rice cooker has sat on the counter for nine years, watching the
same small ritual every single night: two knocks on its lid, as if
it might be asleep, before the lid is lifted. Tonight it finally
answers. The line below is the whole entry -- one voice, one detail,
one punchline saved for the very last words.

The program writes exactly that line to /output/entry.txt and
checks it against the gate first: UTF-8, a single line, 1 to 140
characters, and more than whitespace.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# The entry, chosen from three candidates. The other two were:
#  - "Every night you lift my lid to check if I'm done, let out all
#    my steam, then wonder why dinner's late. I've been ready since
#    seven." (steam-check ritual; punchline lands a beat early)
#  - "You named your plants, your car, your Wi-Fi -- but after nine
#    years of feeding you, I'm still just 'the rice thing'."
#    (naming ritual; funny, but the detail is not a nightly one)
# This one won: the knock is a nightly ritual only the cooker could
# know, the voice stays the machine's throughout, and the turn --
# "I'm just rice" -- waits until the final three words.
ENTRY = (
    "Nine years you've knocked twice on my lid before opening it, "
    "like I might be asleep \u2014 I never sleep. I'm just rice."
)


def validate(line):
    """Return an error string if the line fails the gate, else None."""
    if not line.strip():
        return "entry is empty or only whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line) > MAX_CHARS:
        return "entry is %d chars, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    return None


def read_back(path):
    """Read the written file and return its single line, or None."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    if len(lines) != 1:
        return None
    return lines[0]


def main(argv):
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    if argv and argv[0] == "--check":
        # Dry run: validate only, write nothing.
        print("entry OK: %d chars" % len(ENTRY))
        return 0
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Prove the file on disk is exactly the entry we validated.
    written = read_back(OUTPUT_PATH)
    if written != ENTRY:
        print("mismatch: file on disk differs from ENTRY", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
