#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name and
the real reason behind it. The cat is Oren, the user's real orange cat;
"Oren" is Indonesian for "orange".
"""
import os

LINE = (
    "Oren \u2014 Indonesian for 'orange' \u2014 because he walked in the color "
    "of a sunset, claimed the windowsill, and has glowed there ever since."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
