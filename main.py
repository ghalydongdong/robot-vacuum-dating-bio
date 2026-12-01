#!/usr/bin/env python3
"""Entry for make.fun's "Funniest Robot Vacuum Dating Bio".

Writes the one-line dating bio to /output/entry.txt (the
program/v1 grader contract for this bounty). The line is inside
the brief's 1-160 character limit.
"""

import os

ENTRY = (
    "Autonomous, low-maintenance, great with crumbs: I'll sweep you "
    "off your feet, eat one sock, and be back on my dock by midnight."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
