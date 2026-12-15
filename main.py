"""Name a Tiny Holiday for Today — make.fun entry."""
# Charm mechanic: one swapped seat turns the most familiar room in the
# house into a place you get to visit, no props or spending required.

import os

ENTRY = (
    "Second-Chair Day: tonight, sit in a different chair for one meal "
    "and see your own kitchen like a guest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
