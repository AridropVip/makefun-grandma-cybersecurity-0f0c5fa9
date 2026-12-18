"""Entry: explain a modern job to grandma in one sentence."""

import os

LINE = (
    "Grandma, I am a cloud engineer: I keep everyone's photo albums "
    "in a very expensive sky cupboard, then panic when it rains."
)


def validate(line: str) -> str:
    """Enforce one sentence of at most 25 words for grandma."""
    if "\n" in line.strip():
        raise ValueError("explanation must be a single line")
    if len(line.split()) > 25:
        raise ValueError("explanation must fit in 25 words")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("explanation must be exactly one sentence")
    if "grandma" not in line.lower():
        raise ValueError("explanation should address grandma")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
