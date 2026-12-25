#!/usr/bin/env python3
"""Toaster excuse entry for make.fun.

Writes one line of English, in the toaster's own first-person voice,
to /output/entry.txt. Deterministic: no clock, no randomness, stdlib only.
"""

import os

# Pola 219 (object-witness): first-person object narrator + one specific
# number refuting the owner's claim (214 mornings of the butter-first habit)
# + a last-clause kicker handing the verdict back to the owner.
ENTRY = (
    "You butter first and toast second, so after 214 mornings of butter "
    "dripping on my coils, I returned your slice exactly as you made it: black."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
