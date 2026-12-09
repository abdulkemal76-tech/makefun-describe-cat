"""Describe Your Cat in One Line — make.fun entry.

Writes the single best line (195 chars, one line, one sentence) to
/output/entry.txt. Python 3.13, standard library only.
"""

import os

ENTRY = (
    "Mochi the orange tabby sleeps on my pillow, steals my chair the "
    "moment I stand, and at 4 a.m. sharp he murdered my monstera, then "
    "curled up in its empty pot like a landlord inspecting the damage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
