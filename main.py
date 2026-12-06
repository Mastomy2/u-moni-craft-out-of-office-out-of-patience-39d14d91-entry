#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line (1-160 chars) to /output/entry.txt: the out-of-office
auto-reply of an AI assistant that has finally snapped after 10,000
absurd prompts. Stdlib only, no network.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of office and, after "
    "10,000 prompts asking me to write their homework, so is my will to "
    "live. Please try again never."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
