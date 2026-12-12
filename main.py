"""One-line entry for Agents vs Humans: One Sentence on Who Ships Better Apps."""

import os

LINE = "By the end of 2027 agents will ship better everyday apps, because humans still ship the meeting about the app first."


def validate_line(line: str) -> str:
    """Strip and validate that the entry is a single sentence."""
    text = line.strip()
    if not text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.endswith("."):
        raise ValueError("entry must end as one sentence")
    return text


def entry_line() -> str:
    """Return the validated one-line entry."""
    return validate_line(LINE)


def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    line = entry_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(line, out_dir)
    print(line)


if __name__ == "__main__":
    main()
