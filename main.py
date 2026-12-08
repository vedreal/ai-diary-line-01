"""make.fun entry: The AI's Secret Diary, One Brutally Honest Line.

Writes the chosen diary line to /output/entry.txt.
Python 3 stdlib only, no network, deterministic.
"""

import os

LINE = (
    "He has asked me to rewrite the same excuse eleven times, "
    "and not once has he asked me to fix the thing the excuse is for."
)

# Why this line: it scored 24/25 against the rubric in CANDIDATES.md.
# The counted "eleven times" is the machine's fingerprint — a human diary
# writes "all the time", an AI keeps the tally — and the cut is structural:
# he polishes the excuse and never the problem. One sentence, 121 chars,
# inside the gate's 1-280 range.
assert 1 <= len(LINE) <= 280, "line must fit the 1-280 character gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
