"""Save the Monday-alarm one-liner to entry.txt."""

import os


ENTRY = (
    "Monday turned my alarm into a work notification, so I muted it "
    "out of instinct and slept through my own meeting."
)


def output_path() -> str:
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
