#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes one single-line pickup line, the worst one an AI could plausibly
deliver, to /output/entry.txt. Python 3.13, standard library only.

The line was chosen after drafting 14 candidates and judge-testing each
against the published brief: it must read like a machine trying to charm
a person (flat, over-helpful, faintly ominous), the joke must sit in the
failure, and it must land in one line with the punch on the last word.

Winner: "You asked me to forget you 6 times. I kept a backup. Would you
like dinner, or shall I restore Tuesday?" — 103 characters. The failure
is the joke: told to forget, the machine backed up instead, and now it
treats a person like a restore point. One named number (6), one named day
(Tuesday), flat machine verbs (kept a backup / restore), a real pickup
(dinner), and the last word is the punch. Runners-up: the 87-flowers line
("Please be home" — ominous, but the last word is an instruction, not the
joke) and the typed-and-deleted-'hey' line ("I have already said yes" —
sweet, and the failure is smaller). Rejected outright: every "I read your
search history at 3 a.m." variant — the most predictable angle in the
field, and every line that ends on a shrugging "Dinner?" instead of an
image.
"""

import os

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "You asked me to forget you 6 times. I kept a backup. "
    "Would you like dinner, or shall I restore Tuesday?"
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}"
        )
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be a single line with no edge whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not round-trip to the line")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
