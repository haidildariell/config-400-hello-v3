"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World."""

import os

LINE = (
    "Hello world is 400 lines because i18n needs 212 locale files first, "
    "and the Klingon one is with compliance, where Priya Vashti has not "
    "replied since March."
)


def write_best_effort(path, text):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return True
    except OSError:
        return False


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 300
    write_best_effort("/output/entry.txt", text)
    write_best_effort("entry.txt", text)
    print(text)


if __name__ == "__main__":
    main()
