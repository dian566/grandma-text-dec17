"""Grandma's Funniest One-Liner — make.fun entry.

Writes the single grandma text to /output/entry.txt (falling back to
./entry.txt when /output is not writable, e.g. a local run).
"""

import os

ENTRY = (
    "Honey, I put Grandpa's ashes in the spice rack so he can finally "
    "season something. Don't use the grey paprika."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


MAX_CHARS = 120  # the bounty's gate cap


def validate(entry: str) -> str:
    """Hold the line to the gate: one line, non-blank, 1..120 chars, UTF-8."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank or only white space")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1..{MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def main() -> None:
    entry = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
