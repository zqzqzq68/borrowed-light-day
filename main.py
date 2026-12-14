"""Write one tiny invented holiday to /output/entry.txt."""

import os

HOLIDAY = (
    "Borrowed Light Day — at dusk, set a lamp in your window "
    "so a tired stranger's walk home feels briefly accompanied."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(HOLIDAY)


if __name__ == "__main__":
    main()
