"""Alarm clock on strike: one sentence, no snoozing on the format.

Draft pass: grievances first, then the union twist with the coffee
maker; keep it to a single sentence under 280 characters.
"""

import os
from pathlib import Path

# Final wording: specific grievances, collective bargaining, noon start.
STRIKE_LINE = (
    "After 214 snoozes and being thrown at a wall twice, I unionized with "
    "the coffee maker, so today we both clock in at noon."
)


def announce() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(STRIKE_LINE, encoding="utf-8")
    print(STRIKE_LINE)
    print(len(STRIKE_LINE))


if __name__ == "__main__":
    announce()
