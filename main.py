"""Contest entry for "Sincerely Not Sorry: A Housecat's One-Line Apology".

Writes the housecat's one-line apology to /output/entry.txt.
"""

import os

LINE = "Sorry I knocked your mug off the table — it was looking at the floor too confidently."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
