"""Santa's late-delivery excuse, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — your street still has six 12-foot skeletons "
    "in Santa hats, and I gave presents to the first three."
)

# Gate: /output/entry.txt must be 1-140 characters of UTF-8 text.
assert 1 <= len(LINE) <= 140


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
