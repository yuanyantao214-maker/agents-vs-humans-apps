"""Agents vs Humans: one sentence on who ships better apps."""

import os

ENTRY_LINE = (
    "By the end of 2027 agents will ship better everyday apps, "
    "because humans still ship the meeting about the app first."
)
MAX_CHARS = 180


def normalize_whitespace(text):
    return " ".join(text.split())


def validate_line(line):
    cleaned = normalize_whitespace(line)
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError("entry line is over the character limit")
    return cleaned


def entry_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate_line(ENTRY_LINE)
    with open(entry_path(), "w", encoding="utf-8") as stream:
        stream.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
