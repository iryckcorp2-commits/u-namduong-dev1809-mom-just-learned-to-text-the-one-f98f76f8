#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner entry.

Mom has just sent her very first text and the phone immediately
tells her it was "delivered", which she reads the way her whole
life has taught her to read that word: somebody carried a thing
to somebody. She is still holding the phone, so who did the
delivering? The all-caps panic, the double question marks and the
letter-style sign-off are how a new texter sounds.

The program writes that one line to entry.txt inside the harness
output folder when that folder exists, and to a local output
folder otherwise, so it can also be run by hand.
"""

from pathlib import Path

LINE = (
    "IT SAYS DELIVERED. WHO DELIVERED IT?? "
    "I AM STILL HOLDING THE PHONE. Love, Mom"
)


def destination() -> Path:
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path("output")
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def guard(text: str) -> None:
    """Refuse anything outside the gate: 1 to 120 chars, one line."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"line is {len(text)} chars, gate allows 1-120")
    if "\n" in text or not text.strip():
        raise ValueError("line must be one non-empty line")


def main() -> None:
    guard(LINE)
    target = destination()
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
