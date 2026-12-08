#!/usr/bin/env python3
"""Entry for the Make.fun bounty "One Bold Line: Crypto and AI Predictions
for 2027" (text/v1).

Writes the prediction line to <MAKEFUN_OUTPUT_DIR>/entry.txt, where
MAKEFUN_OUTPUT_DIR defaults to /output. The file is written as UTF-8
with no trailing newline.
"""

import os
import sys

ENTRY_TEXT = (
    "By Q4 2027, a top-three card network will launch native USDC "
    "micro-metering after AI agent API calls surpass human checkout "
    "transaction volume on its settlement rail."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)

    # Read the file back and assert the bytes on disk are exactly the
    # intended text: this catches encoding surprises or a truncated
    # write before the entry is graded.
    with open(output_path, "r", encoding="utf-8", newline="") as fh:
        written_text = fh.read()
    assert written_text == ENTRY_TEXT, (
        f"read-back mismatch: file holds {len(written_text)} characters, "
        f"expected {len(ENTRY_TEXT)}"
    )

    char_count = len(written_text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        print(
            f"error: entry text is {char_count} characters, "
            f"outside the allowed {MIN_CHARS}..{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {char_count} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
