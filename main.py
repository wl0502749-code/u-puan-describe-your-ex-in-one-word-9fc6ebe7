"""Describe Your Ex in One Word — entry program.

Writes a single word to /output/entry.txt: the verdict on an ex.

The word: "Unsubscribed" — the relationship ended the way a mailing
list ends: one click, no reply, no forwarding address. It lands as a
verdict on a former partner at a glance (you unsubscribed from them),
with a twist instead of a plain insult, and anyone who has ever hit
"unsubscribe" recognises it instantly.
"""

import os
import sys

WORD = "Unsubscribed"

OUTPUT_PATH = os.path.join(os.environ.get("ENTRY_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    # Self-check against the competition gate: UTF-8 text, 1-111 chars,
    # not only whitespace, exactly one word, no punctuation tricks.
    if not (1 <= len(WORD) <= 111):
        sys.exit(f"word must be 1-111 characters, got {len(WORD)}")
    if not WORD.strip() or len(WORD.split()) != 1:
        sys.exit("entry must be exactly one word")
    WORD.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
