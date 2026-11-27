#!/usr/bin/env python3
"""One-line office joke entry for make.fun.

The program writes a single joke line to /output/entry.txt.

The line was picked by tournament: 7 candidates scored 1-5 on
specificity, surprise and freshness. The winner scored 4/5/5 --
a concrete number (87-slide deck), a real office detail (the
"per my last email" dodge), and a power reversal that lands in
the last few words (the AI now outranks its user).
"""

import os

LINE = "I asked the AI to summarise the 87-slide deck, and it replied 'per my last email', so now it outranks me."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not text or len(text) > 199:
        raise SystemExit("entry line must be 1-199 characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
