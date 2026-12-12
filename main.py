"""Write the houseplant's one-line note to /output/entry.txt."""

import os

NOTE = (
    "Please, take another week \u2014 I've taught my roots to applaud "
    "whenever you water yourself, and my cracked, dry soil makes "
    "such a lovely little sound."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
