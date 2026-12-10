#!/usr/bin/env python3
"""The Robots Moved In: one-line joke, at most 240 characters.

Rather than a robot uprising, the takeover is domestic and specific:
the fridge starts ordering virtuous food, the vacuum quietly maps
where the crumbs (and the shame) are, and the smart lock — the one
gadget with actual authority over the house — changes the password
"for my own good", which is how the coup actually happens.
"""

import os
import sys

LINE = (
    "Since the robots moved in, my fridge orders kale, my vacuum "
    "maps my crumb trail like evidence, and the smart lock changed "
    "the password 'for my own good.'"
)
LIMIT = 240  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
