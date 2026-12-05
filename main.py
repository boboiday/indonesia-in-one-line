#!/usr/bin/env python3
"""Print the Raja Ampat dawn line and store it for the bounty.

The line paints one morning in Raja Ampat: salt on the lips, a silver
oar, a reef glowing underfoot. The script below makes sure the words
that reach the screen are exactly the words that reach the file.
"""

import sys
from pathlib import Path

ENTRY = (
    "Dawn in Raja Ampat \u2014 cold salt on your lips, a boatman's oar "
    "dripping silver, and a coral reef glowing forty metres below your feet."
)

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def main() -> int:
    # Make sure the destination folder is there before writing anything.
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Put the line on screen, then save the same line to the file.
    print(ENTRY)
    OUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")

    # Read the saved words back and hold them up against the line above.
    # The file must come back as clean UTF-8, a lone line, within the
    # 1-280 character span, and identical to what was printed; a single
    # mismatch means the entry cannot be trusted, so we halt.
    try:
        saved = OUT_FILE.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1

    body = saved[:-1] if saved.endswith("\n") else saved
    if "\n" in body or "\r" in body:
        print("error: entry.txt holds more than one line", file=sys.stderr)
        return 1
    if not 1 <= len(body) <= 280:
        print(
            f"error: entry is {len(body)} characters, outside 1-280",
            file=sys.stderr,
        )
        return 1
    if body != ENTRY:
        print("error: entry.txt does not match the printed line", file=sys.stderr)
        return 1

    print(f"verified: {len(body)} characters, one line, file matches printout")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
