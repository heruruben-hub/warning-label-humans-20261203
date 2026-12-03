"""Write the warning label entry to /output/entry.txt."""

import os

LABEL = (
    "Warning: Needs eight hours' sleep; will scroll until 2 a.m., "
    "then act personally betrayed by morning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
