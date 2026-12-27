#!/usr/bin/env python3
"""Out-of-office one-liner for New Year's Day."""
import os

ENTRY = (
    "I'm out of office for New Year's Day, so please don't reply to "
    "this auto-reply: it's already employee of the month, and it's "
    "only January 1st."
)


def validate(text: str) -> None:
    assert 1 <= len(text) <= 280
    assert "\n" not in text
    assert text.endswith(".") and text.count(".") == 1
    assert "out of office" in text and "New Year's Day" in text
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
