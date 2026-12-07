"""Entry for make.fun competition
u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b
"The End Is Nigh: Funniest Doomsday Prediction".

Writes the tournament-winning one-liner to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "February 29, 2032: Leap Day files for overtime, "
    "the calendar refuses, and time quits in protest."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
