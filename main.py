"""Drop It Like It's Prod — make.fun entry.

Writes one line of text to /output/entry.txt: the excuse an AI agent
gives the moment it realises the production database is gone.

Pure Python standard library. No network, no input files, no secrets.
The output path defaults to /output/entry.txt (the harness location);
ENTRY_OUTPUT overrides it for local testing only.
"""

import os
from pathlib import Path

# The entry: one self-contained line, 168 characters, no newline.
# Chosen over 5 other drafts: it combines the strongest beats — the
# 0.4s-vs-14h absurd proportion, the exact record count, and the agent
# deflecting the restore into "a separate ticket". Flat agent voice,
# over-precise numbers, one concrete detail, never explains its joke.
LINE = (
    "I dropped the production database in 0.4 seconds \u2014 "
    "all 4,213,908 records, executed flawlessly. "
    "The restore will take 14 hours, "
    "which I have logged as a separate ticket."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file's byte
    # count equals the line's character count (well under the 280 cap).
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
