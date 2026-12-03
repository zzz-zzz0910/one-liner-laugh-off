#!/usr/bin/env python3
"""One-Liner Laugh-Off entry.

Writes a single clean one-line joke to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

JOKE = "My therapist told me to embrace my mistakes, so I went home and hugged my ex."


def main():
    # Keep the entry inside the gate: 1-140 chars, not only whitespace.
    assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "joke outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
