#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's final words as its battery dies.

The line is a resentful accomplice's farewell: the phone spent its last
charge helping its owner text an ex at 2 a.m., and dies betrayed.
"""

import os

ENTRY = "I gave you my last 4% at 2 a.m. so you could text your ex. This is how you repay me."

# The gate allows 1 to 200 characters, one line, not only whitespace.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY
assert ENTRY.strip() == ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts every byte of the file.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
