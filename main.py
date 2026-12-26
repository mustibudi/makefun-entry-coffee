"""Note for the shared coffee machine.

Writes the single-line note to /output/entry.txt, ready to print
and tape above the pot.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

NOTE = (
    "To whoever left two drops at 8:47: thanks for keeping the pot "
    "technically not empty. Please brew a fresh one next time — "
    "we're coworkers, not lawyers."
)


MAX_LENGTH = 180


def validate(text: str) -> str:
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("the note has to be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"{len(text)} characters; limit is {MAX_LENGTH}")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validate(NOTE), encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
