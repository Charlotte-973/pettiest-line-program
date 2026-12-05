"""The Pettiest Line a Program Ever Delivered.

Writes a single line (at most 140 characters) naming the pettiest thing
a piece of software has ever done to a person, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python 3.13, standard library only. No network, no files outside the repo.
"""

import os

LINE = (
    "Judge, my printer waited until page 47 of 48 to whisper 'low ink', "
    "then refused to print the last page in black and white."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads outputs as another user: the folder must be 0755
    # and the file 0644 from the moment they exist.
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
