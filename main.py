"""The Fridge Texts at 3AM — one-line make.fun entry.

Writes the fridge's 3am text message to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to the current directory).
"""

import os

LINE = (
    "third visit tonight. you took nothing, whispered 'no,' and left. "
    "the leftover cake is taking it personally."
)


def main() -> None:
    # Guard the one-line gate before writing anything: a single line,
    # 1-120 characters, so entry.txt is always a valid submission.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
