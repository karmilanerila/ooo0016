#!/usr/bin/env python3
"""Funniest out-of-office reply for New Year's Day (make.fun entry).

Writes /output/entry.txt as UTF-8, a single sentence of 1-280 chars.
The auto-reply is the only worker on duty, so it is already employee
of the month on January 1st.
"""
import os

ENTRY = (
    "I'm out of office for New Year's Day, so please don't reply to "
    "this auto-reply: it's already employee of the month, and it's "
    "only January 1st."
)


def validate(text: str) -> None:
    """Brief format gate: 1-280 chars, one sentence, UTF-8 encodable."""
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be one sentence"
    assert "out of office" in text, "entry must say out of office"
    assert "New Year's Day" in text, "entry must name New Year's Day"
    assert "employee of the month" in text, "punchline device missing"
    assert text.endswith("January 1st."), "punchline must land last"
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    # Employee of the month, effective January 1st.
    main()
