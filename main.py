# SPDX-License-Identifier: MIT
"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes exactly one original sentence (117 characters, gate is 1-140)
to /output/entry.txt, spoken by a phone whose battery just hit 3%.
"""

import os

LINE = (
    "At 3%, this is my final notification: your screen time is up 400%, "
    "so my death is officially a wellness intervention."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it passes the contest gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
