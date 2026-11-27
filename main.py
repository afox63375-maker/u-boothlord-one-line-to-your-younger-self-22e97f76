#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes a single line of English text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset).

The line is the one thing its writer would send back to their younger
self if a single line were all they got: concrete, lived-in, and
addressed to that kid directly.
"""

import os

LINE = (
    "Don't sell the red bike at sixteen, kid \u2014 forty bucks won't "
    "buy back the one thing you ever owned that only wanted to go faster."
)


def main() -> None:
    # Enforce the gate ourselves before writing: one line, 1-200 chars,
    # no trailing newline (a newline would read as a second line).
    if not LINE or len(LINE) > 200 or "\n" in LINE or LINE != LINE.strip():
        raise ValueError("entry line fails the gate: must be one line, 1-200 chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
