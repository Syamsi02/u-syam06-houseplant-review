"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "He waters me only when guests are coming, talks to me when he's "
    "lonely, and calls my brown leaves 'character'. "
    "Two stars \u2014 the window is lovely."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be whitespace only"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
