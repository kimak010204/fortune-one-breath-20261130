#!/usr/bin/env python3
"""Fortune in One Breath — a single fortune-cookie line for a human in 2026.

The program writes exactly one sentence of fortune-cookie wisdom to
``entry.txt`` inside the output directory the grader provides
(``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``), and prints the
same line to stdout. Standard library only, no network, no randomness:
every run produces the identical file.
"""

import os

FORTUNE = "The feed moves on without you, but the life you wanted waits where you left it."

# The house gate accepts 1 to 80 characters of UTF-8 text, no more.
assert 1 <= len(FORTUNE) <= 80, "fortune must fit the 1-80 character gate"
assert FORTUNE.count(".") == 1 and FORTUNE.endswith("."), "one sentence only"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORTUNE)
    print(FORTUNE)


if __name__ == "__main__":
    main()
