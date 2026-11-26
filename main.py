#!/usr/bin/env python3
"""Entry for make.fun 'How Many Tabs Do You Have Open?'.

Writes one number, digits only (1-5 chars): the tab count.  Output
goes to the output directory's entry.txt: MAKEFUN_OUTPUT_DIR when
set, else /output, else ./output next to this file.  No network use.
"""
import os

LINE = "404"

MAX_CHARS = 5


def validated_line():
    """The entry, checked: digits only, 1-5 chars."""
    digits = LINE.strip()
    if not 1 <= len(digits) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d chars, got %d"
                         % (MAX_CHARS, len(digits)))
    if not digits.isdigit():
        raise ValueError("entry must be digits only")
    return digits


def main():
    candidates = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        candidates.append(env)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    last_err = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(validated_line() + "\n")
            print(path)
            return
        except OSError as e:
            last_err = e
    raise last_err


if __name__ == "__main__":
    main()
