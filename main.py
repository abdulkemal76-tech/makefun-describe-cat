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
    # The brief's gate: UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
