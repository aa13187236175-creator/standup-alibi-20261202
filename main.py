#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

Writes a one-line excuse for missing the morning standup to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). One line,
132 characters, inside the 180-character gate.
"""

import os

LINE = ("Sorry I missed standup — my smart speaker heard \"stand up\" and "
        "played a workout video, so technically I did stand up, just not "
        "here.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
