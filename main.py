"""Taste of Home: One Line, One Trick — writes the entry line to /output/entry.txt."""

import os
import sys

LINE = "Mum's nasi goreng: drizzle kecap manis round the smoking wok so it hisses into caramel over garlicky day-old rice and a crisp-edged egg; Dad asks for kerupuk, mouth full, burns his tongue every time."
MAX_CHARS = 200


def guard(line: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-200 characters, one line, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} gate")
    line.encode("utf-8")  # raises if not encodable
    return line


def write_entry(line: str) -> str:
    """Write the guarded line with no trailing newline; fall back locally if /output is unwritable."""
    text = guard(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        return local


def main() -> int:
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
