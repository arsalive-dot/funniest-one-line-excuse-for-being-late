#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late".
Stdlib only. Writes exactly one line (119 characters) every run.
"""

import os

LINE = (
    "Sorry I'm late — the lift broke between floors and I small-talked "
    "my way out with a man who collects antique doorbells."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
