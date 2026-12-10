#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one short line to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt):
the sentence this mom has repeated ten thousand times, word for word the
way she says it, at the dinner table, every single day.
"""

import os

LINE = "Makan dulu, nasinya dingin \u2014 nanti nasinya nangis, HP-nya nggak ke mana-mana."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
