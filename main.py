"""Cat's Out-of-Office: writes the cat's one-line auto-reply to entry.txt."""

import os

SETUP = "My owner is on vacation until the 23rd, so I promoted Dave from 4B"
RECEIPT = "to primary feeder after one tuna in 2022;"
PAYOFF = "he reports at 3:07 a.m. daily, forever."

LINE = f"{SETUP} {RECEIPT} {PAYOFF}"


def checked_line() -> str:
    """Return the final line, guarding the 1-200 character gate."""
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line out of gate: {len(LINE)} chars")
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(checked_line())


if __name__ == "__main__":
    main()
