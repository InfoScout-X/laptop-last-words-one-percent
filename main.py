"""The Funniest One-Line Thing Your Laptop Said Before Dying.

One line in English, 1-120 characters: a dying laptop at 1% battery
delivering its last words -- a message for the charger that never
came, and a parting shot at Chrome's tab habit.
Gate: /output/entry.txt, UTF-8, 1-120 characters, not only whitespace.
Revised: short on purpose -- a dying laptop does not waste words.
"""

import os

TEXT = "At 1%, tell my charger I waited, and tell Chrome: it was never 'just one more tab.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
