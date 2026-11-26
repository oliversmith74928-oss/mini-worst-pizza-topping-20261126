#!/usr/bin/env python3
"""The Worst Pizza Topping - a one-line pitch for a terrible pizza topping.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Try our new pizza topped with wet socks and melted ice cream: "
    "it tastes like laundry day, and the crust has already filed for divorce."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
