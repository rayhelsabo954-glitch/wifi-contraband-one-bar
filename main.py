"""One word for your Wi-Fi speed right now.

The word is Contraband: the signal is one bar, and even that bar
was smuggled from next door. One word, then a six-word note.
"""

import os

LINE = "Contraband. One bar, smuggled from next door."


def main() -> None:
    word, _, note = LINE.partition(". ")
    if len(word.split()) != 1:
        raise ValueError("entry must open with exactly one word")
    if len(note.split()) > 8 or len(note) > 100:
        raise ValueError("note must be at most 8 words and 100 characters")
    if not (1 <= len(LINE) <= 180):
        raise ValueError(f"entry must be 1 to 180 chars, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars, note {len(note.split())} words")


if __name__ == "__main__":
    main()
