"""Delete Prod, Say Please — one polite line, left behind with care."""

import os

LINE = (
    "Good evening, and I'm so sorry: I've deleted the production database, "
    "every row. Please, take my chair — I'll retype your customers "
    "from memory, alphabetically, starting with the ones I liked most."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
