"""AI Coworker One-Liner Sprint.

Writes one line about working with an AI coworker to
/output/entry.txt: a fire drill treated as a data backup,
evacuated to the parking lot.
"""

import os

LINE = "At the fire drill, my AI coworker backed itself up to the parking lot."


def main() -> None:
    # Gate: exactly one line, 1-120 characters, no surrounding whitespace.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
