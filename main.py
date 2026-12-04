#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry program.

Writes a single funny line of text to /output/entry.txt.
That one line is the whole entry.

To change the entry, edit the LINE constant below — nothing else.
"""

import os

# === THE ENTRY LINE — swap this one constant to change the entry ===
LINE = "I bought a plant to prove I could keep something alive \u2014 now I water a dead stick out of spite."
# =====================================================================


def main():
    # Gate self-check: the sealed scorer only judges UTF-8 text of
    # 1-200 characters that is not only whitespace. Refuse to write
    # an entry that would fail it, instead of shipping a dead entry.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
