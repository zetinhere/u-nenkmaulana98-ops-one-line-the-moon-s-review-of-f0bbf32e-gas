#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) to /output/entry.txt,
in the voice of the Moon reviewing Earth after four billion years.
"""

import os

# Revised for rhythm: two concrete Moon facts (tidal locking, the
# twice-daily tides) in a clipped list, then the sting — Earth's own
# lights are why nobody looks up anymore.
LINE = (
    "Four billion years, same face every night, your tides pulled "
    "twice a day — and you built lights so bright you stopped looking up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
