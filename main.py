"""What the Fridge Grumbles at 2 AM (max 139 characters).

Writes one original refrigerator complaint line to /output/entry.txt.
"""

import os

LINE = (
    "It's 2 AM. You've stared at me three times, eaten nothing, "
    "and somehow I'm the one who needs to chill."
)


def validate(line: str) -> str:
    """Return the stripped line, enforcing the one-line / 139-char rules."""
    cleaned = line.strip()
    assert cleaned, "line must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, (
        "line must be a single line"
    )
    assert len(cleaned) <= 139, (
        f"line is {len(cleaned)} characters, over the 139 limit"
    )
    return cleaned


LINE = validate(LINE)


def main() -> None:
    # Re-validate right before writing so /output/entry.txt can never
    # contain more than one line or exceed 139 characters.
    line = validate(LINE)
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
