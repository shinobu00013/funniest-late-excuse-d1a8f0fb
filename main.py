"""Write one late excuse for the make.fun bounty entry."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 dream-you held this meeting "
    "and wouldn't stop asking questions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
