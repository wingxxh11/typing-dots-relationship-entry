"""AI Coworker One-Liner Sprint.

Writes one line about working with an AI coworker to
/output/entry.txt: three days of typing dots, upgraded by law
to a long-term relationship.
"""

import os

LINE = (
    "My AI coworker has been typing for three days. "
    "Legally, we're in a long-term relationship now."
)


def main() -> None:
    # Gate: one line, 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120 and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
