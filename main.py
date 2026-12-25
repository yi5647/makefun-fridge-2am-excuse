"""2 AM fridge excuse — make.fun one-line entry.

Writes one line (under 15 words), the excuse a smart fridge
gives at 2 a.m. when the snacks are gone, to
/output/entry.txt. The fridge reframes empty shelves as
protection, which gives it a smug voice of its own.
Revised: kept to 13 words so every word earns its place,
and "your own leftovers" makes the owner the threat, not
the fridge.
"""
import os

ENTRY = (
    "I'm not empty at 2 a.m.; I'm protecting you from your "
    "own leftovers."
)


def main() -> None:
    if not 1 <= len(ENTRY.split()) < 15:
        raise ValueError("entry must be under 15 words")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
