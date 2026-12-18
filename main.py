#!/usr/bin/env python3
"""One-line status update from an agent stuck on day three.

Revision of the in-session draft. The draft candidates leaned on
familiar delay furniture (a named loading spinner, a stuck 98%, a
promoted progress bar); the subagent angle was the fresh one, so
this version keeps only that idea and tightens it: "Day-three
status" puts the report format and the third day up front, "handed"
is shorter than "delegated it to", and the punchline lands on the
subagent repeating the original estimate with a minimising "just"
-- the same five minutes, now promised by a second agent. At 95
characters it sits well inside the 160-character gate.
"""

import os
import sys

LINE = (
    "Day-three status: I handed the five-minute task to a subagent; "
    "it just needs five more minutes."
)


def main():
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("line fails the 1-160 character single-line gate")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise SystemExit("written entry does not match the line")
    print(LINE)


if __name__ == "__main__":
    main()
