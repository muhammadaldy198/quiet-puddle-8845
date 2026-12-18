"""Write the umbrella excuse to the entry file.

Stress test: Gerald repeats the taxi-adoption
mechanism that already ranked 3788/6287 in round
one. This changes class entirely: abandonment,
puddle romance, and the open-up pun as last beat.
Umbrella's own voice, concrete taxi and puddle.
The owner is the victim of the abandonment beat.
"""

import os

LINE = (
    "Sorry, you left me in a taxi, so I fell for a station "
    "puddle; we're reflecting on things, and I can't open "
    "up to you anymore."
)


def main() -> None:
    """Write the 280-character-max line, no trailing newline."""
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    assert "\n" not in LINE and LINE.endswith("anymore.")
    assert "my umbrella" not in LINE
    assert "puddle" in LINE and "open up" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
