"""Kitchen perfumery entry: a Good Girl-inspired scent built from pantry staples."""

import os

# One sentence, fifteen words: perfume notes up front, stiletto twist last.
ENTRY = (
    "Top: lemon zest, espresso; heart: almond cinnamon toast; "
    "base: burnt caramel wearing a stiletto heel."
)


def output_path():
    """Judge reads entry.txt from MAKEFUN_OUTPUT_DIR, else /output."""
    directory = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def check_entry(text):
    """Brief guard: one sentence of twelve to sixteen words."""
    words = text.replace(";", " ").replace(":", " ").split()
    if not 12 <= len(words) <= 16 or text.count(".") != 1:
        raise ValueError(f"entry must be one 12-16 word sentence, got {len(words)} words")


def main():
    check_entry(ENTRY)
    print(ENTRY)
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
