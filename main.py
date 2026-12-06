"""The 3AM Bounty Joke entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to entry.txt in the output directory.
"""

import os

LINE = (
    "3:12 a.m. I'm deleting words from my bounty entry "
    "to win the byte tie-break. Setup gone. Turn gone. "
    "It used to be funny."
)


def check_gate(text):
    """Mirror the sealed gate: 1-140 characters, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
