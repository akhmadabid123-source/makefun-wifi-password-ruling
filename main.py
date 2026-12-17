"""One reply that ends a heated group chat, 25 words or fewer.

Mock-official ruling with real stakes: the house Wi-Fi password
becomes the correct answer, so being right is rewarded with internet
and everyone else with character development — punch last.
"""

import os

ENTRY = (
    "Ruling: I'm changing the house Wi-Fi password to the correct "
    "answer, effective now. Whoever's right gets internet; everyone "
    "else gets character development."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
