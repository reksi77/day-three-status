"""Write the day-three status update to /output/entry.txt.

The bounty gate wants UTF-8 text of 1 to 160 characters: one line,
a single sentence, deadpan. This program holds that line and writes
it exactly, with no trailing newline.
"""

import os
import sys

LINE = (
    "Day three of the five-minute comma fix: the comma is corrected, "
    "and the file has acquired a table of contents and a foreword."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> str | None:
    """Return why the text would fail the gate, or None if it passes."""
    if not 1 <= len(text) <= 160:
        return f"{len(text)} characters, outside 1-160"
    if not text.strip():
        return "only whitespace"
    if "\n" in text or "\r" in text:
        return "more than one line"
    return None


def main() -> int:
    problem = check_gate(LINE)
    if problem is not None:
        print(f"line fails the gate: {problem}", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Read the file back as bytes and confirm it is exactly the line,
    # UTF-8, with nothing appended — the gate reads the file, not LINE.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        print("entry.txt does not match the line byte for byte", file=sys.stderr)
        return 1
    problem = check_gate(written.decode("utf-8"))
    if problem is not None:
        print(f"entry.txt fails the gate: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
