#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Dear Dimas,

I won't say the $214 will come back. It won't, and you know it.

At 2:17 a.m. you bought what the group chat was shouting about, then panic-sold three hours later. That was your motor service money. I still keep a screenshot of my own red portfolio from years ago. I know that sick feeling.

The mistake wasn't buying or selling. It was deciding alone at 2 a.m., tired and scared of missing out. My only rule now: no trades after midnight, and no money decisions alone while panicking.

Tonight, write 214 on paper, fold it in a drawer, charge your phone in the kitchen, and eat something warm with both hands.

The money isn't coming back, Dimas. But you will.

- your friend
"""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
