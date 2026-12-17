"""One-line excuse entry: writes entry.txt to the output directory."""

import os

ENTRY = (
    "I invented a QA department called Gerald, staff of 1"
    "—me in a different font—and Gerald's only official "
    "report was 'works on my machine.'"
)


def validate_entry(text):
    """Gate check: UTF-8 text, 1-280 characters, exactly one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    validate_entry(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
