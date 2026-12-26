"""Coffee machine note entry.

Writes a single-line note (at most 180 characters) to
/output/entry.txt so it can be printed and taped to the
shared coffee machine.
"""

from pathlib import Path

MAX_LENGTH = 180
OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Congrats to whoever left two drops: you've invented "
    "homeopathic coffee. For the full-strength version, please "
    "press BREW after your last cup. Standup is painful enough. Thanks!"
)


def validate_entry(text: str) -> str:
    """Return text unchanged if it fits the note rules, else raise."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_LENGTH}"
        )
    return text


def main() -> None:
    """Validate the note, then write it to the output file."""
    note = validate_entry(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(note, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
