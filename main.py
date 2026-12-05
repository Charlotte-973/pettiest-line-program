#!/usr/bin/env python3
"""Write the winning one-line entry for 'The Pettiest Line a Program Ever Delivered'.

Writes a single 122-character line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "Judge, my printer waited until page 47 of 48 to whisper "
    "'low ink', then refused to print the last page in black and white."
)


def main():
    # Gate check mirroring the grader: 1-140 chars, single line, not blank.
    if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line fails the 1-140 char single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Only the entry FILE is chmod'ed (0644); never the output directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
