"""Entry program: writes the coffee machine note to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Congrats to whoever left two drops: you've invented "
    "homeopathic coffee. For the full-strength version, please "
    "press BREW after your last cup. Standup is painful enough. Thanks!"
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > 180:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 180")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
