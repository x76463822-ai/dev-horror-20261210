"""Write the one-sentence dev horror story to /output/entry.txt."""

import os

STORY = (
    "For six months every password reset had gone to the example inbox "
    "left in the production config, and tonight it replied with the "
    "admin's new password."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    main()
