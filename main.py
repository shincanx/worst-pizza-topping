#!/usr/bin/env python3
"""Write the worst-pizza-topping pitch to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = "Our new topping: yesterday's cold fries, reheated on the pizza so they arrive both soggy and somehow still frozen in the middle."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError(f"entry must be 1-200 non-blank chars, got {len(ENTRY)}")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
