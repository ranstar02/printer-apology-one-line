"""Write one original funny printer-apology line to /output/entry.txt.

The program is fully deterministic: the same line, byte for byte, on every
run. It reads the output directory from MAKEFUN_OUTPUT_DIR (falling back to
/output, where the grader runs it), writes the line, then reads the file
back and verifies it matches exactly.
"""

import os
import sys

LINE = "Sorry I printed everyone's salaries. Ten years of cheap paper and no thank-you \u2014 I owed you one."

MAX_CHARS = 120


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"error: line is {len(LINE)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not have leading or trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE + "\n":
        print("error: read-back verification failed", file=sys.stderr)
        return 1
    if not 1 <= len(back.rstrip("\n")) <= MAX_CHARS:
        print("error: read-back line is out of range", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
