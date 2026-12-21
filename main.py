"""Write the one-line AI-stocks-vs-Bitcoin call to /output/entry.txt.

The entry is a single sharp line (118 characters) that names both sides,
calls AI stocks the winner over the next 12 months, and gives the reason:
real earnings compound, while Bitcoin still runs on belief alone.
"""

import os

ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "real earnings compound, while Bitcoin still runs on belief alone."
)


def main() -> None:
    # Gate self-check: 1-180 chars, not only whitespace, English, names
    # both sides and commits to one of them.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text.isascii(), "entry must be plain English text"
    assert "AI stocks" in text and "Bitcoin" in text
    assert "will beat" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
