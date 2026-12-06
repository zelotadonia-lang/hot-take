#!/usr/bin/env python3
"""Hot Take entry: one line about AI coding agents, printed exactly as judged.

That line is the entire entry, so leave it untouched character for character.
"""

import os

ENTRY = "The ticket said build a login page, so the agent built one, and now we have three login pages, two auth systems, and a ticket that says done."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
