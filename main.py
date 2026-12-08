#!/usr/bin/env python3
"""Write the agent's overnight report to the output directory.

The report is one line, kept in entry.txt beside this file. This program
checks it against the gate (one line, 1 to 140 characters) and writes it,
with no trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt, or to
/output/entry.txt when that variable is unset. Standard library only; the
output is the same bytes on every run.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 140


def load_line():
    """Return the report line from entry.txt, or raise if it breaks the gate."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        raise ValueError("entry.txt is empty")
    if len(line.splitlines()) != 1:
        raise ValueError("entry.txt must hold exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d characters, limit is %d" % (len(line), MAX_CHARS))
    return line


def main():
    line = load_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Binary mode: no newline translation, so the bytes match on any platform.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(line.encode("utf-8"))
    print("%s  [%d chars]" % (line, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
