#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line -- entry 2.

Writes the one-line plan to /output/entry.txt. The gate requires UTF-8
text of 1 to 240 characters, not only white space.
"""

import os

ENTRY = (
    "Buy a $12 pump-and-patch kit, $8 of inner tubes and a $5 chalk sign; "
    "fix flats at the trailhead for $10, 4 riders a day = $280 in 7 days. "
    "Start at the busiest trail today; if no riders, move to the beach path."
)


def main():
    # The gate refuses anything outside 1-240 characters, so check the
    # line before writing it instead of shipping an invalid entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate needs 1-240"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
