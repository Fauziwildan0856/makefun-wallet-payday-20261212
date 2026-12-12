#!/usr/bin/env python3
"""Entry for make.fun bounty: "Your Wallet the Day After Payday: One Honest Line".

Writes one honest line, in the wallet's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output), then reads it
back and verifies it is a single line of 1-200 characters.
"""

import os
import sys

ENTRY = (
    "Yesterday I held rent, a $47 Steam sale and your cousin's wedding "
    "envelope; today I'm a loyalty card with one stamp, three receipts "
    "and a coin you're saving for a shopping cart."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("error: read-back does not match entry", file=sys.stderr)
        return 1
    if "\n" in written.strip():
        print("error: entry is not a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry is {len(written)} characters, limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {len(written)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
