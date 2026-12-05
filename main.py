#!/usr/bin/env python3
"""Entry for make.fun competition
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

Writes one line to /output/entry.txt: the resignation letter of an alarm
clock that has finally had enough of its owner. The clock filed its
resignation three weeks ago; the owner snoozed it. So it resigns again,
in writing this time, since six years of ringing never once woke the
owner on time. The humour is the clock's dead-serious bureaucracy, not
a bolted-on punchline.

Fully deterministic: one fixed string, no network, no randomness, no
clock, no environment input. Every run writes byte-identical output.
"""

import os

# The gate allows 1 to 199 characters of UTF-8 text; refuse to write
# anything outside it rather than submit an invalid entry.
MAX_CHARS = 199

LINE = (
    "I submitted my resignation three weeks ago. You snoozed it. "
    "Effective this morning, I resign \u2014 in writing, since six years "
    "of ringing never once woke you on time."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
