"""The Funniest One-Line Excuse for Being Late entry.

Writes the entry text to /output/entry.txt (gate: UTF-8 text, 1-120 characters).
"""

import os

TEXT = "Sorry I'm late; I got stuck behind a man teaching his parrot to say “we're almost there” at every red light."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
