"""Sell a comb to a bald man in one line — make.fun entry.

Writes the single sales line (product, price, and the buyer's morning
ritual) plus a trailing newline to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY_TEXT = "For the man with nothing to comb: the Executive Scalp Ritual — two minutes of teeth-on-skin massage every morning, $9, because dignity is a routine, not a hairstyle."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
