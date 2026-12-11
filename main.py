"""The Funniest One-Line Excuse for Being Late entry.

Writes one funny excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, exactly one line.
The joke: a stranger teaching his parrot to say "we're almost there"
at every red light -- reassuring, useless, and very committed.
"""

import os

TEXT = (
    "Sorry I'm late; I got stuck behind a man teaching his parrot "
    "to say \u201cwe're almost there\u201d at every red light."
)


def main() -> None:
    # One line, one file: the whole entry is the excuse above.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
