"""Polished to a Reflection — make.fun one-line excuse entry.

Writes the exact entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "6:47 Monday, Dana: my dull burrs aren't grinding your 18g of beans "
    "— they're polishing each one until it can see its reflection."
)


def main() -> None:
    # Bounty gate: a single line of 1-160 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
