"""The Office One-Liner Open — writes one office joke to /output/entry.txt."""

import os

LINE = "I asked IT for a quieter keyboard. Now I hear four conversations, none of them mine."


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
