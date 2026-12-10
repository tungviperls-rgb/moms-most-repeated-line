#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

One line: the sentence my mom has repeated ten thousand times.
First person, one concrete detail (the 6:47 all-caps text), one scene
(the morning message), one twist (I still lie "yes" before opening
the fridge). Prints the line to stdout and writes it to
/output/entry.txt (single line, under 200 characters).
"""

import os

ENTRY = (
    'Every morning at 6:47 my phone lights up: "DID YOU EAT YET?" '
    "I'm 34, married, fridge full of food — and my thumb still types "
    '"Yes, Mom" before I\'ve even opened it.'
)


def main() -> None:
    line = ENTRY.strip()
    print(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
