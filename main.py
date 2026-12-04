"""The One-Sentence Office Joke-Off entry.

Writes the champion joke verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout.

The entry is a fixed string: the program's only job is to deliver it
unchanged. No network, no file reads, no secrets, no randomness.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I spent a whole meeting passionately making my case on mute, and my "
    "manager called it my best contribution of the quarter."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
