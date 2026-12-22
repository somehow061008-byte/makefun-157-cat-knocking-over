"""Entry for the make.fun contest "The Funniest One-Line Excuse Your Cat
Gave for Knocking It Over".

Running this script writes the exact entry text to /output/entry.txt
(creating /output if needed) and prints it to stdout.
"""

import os

ENTRY = (
    "I tapped it three times while holding direct eye contact; "
    "at that point it wasn't an accident, it was a formally served eviction."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text: str) -> None:
    """Validate the entry against the contest rules: one line, 1-280 chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            f"Entry is {len(text)} characters; the contest allows 1-280."
        )


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
