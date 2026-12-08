#!/usr/bin/env python3
"""SOL 24-hour low call for the make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours".

Writes one line to /output/entry.txt: one exact predicted lowest SOL
price in USD for the next 24 hours, plus the reason.

The grading sandbox has no network, so this program ships a market
snapshot (Coinbase Exchange SOL/USD daily candles + ticker, captured
2026-12-08T15:19Z, spot $59.10) and computes the call from it.

Method — the flush-retest rule. SOL capitulated on Dec 4 from the
$72 handle to a $52.10 low, and the bounce since has stalled under
the $62.95 high twice. A capitulation flush gets its low retested
before a base is real, and the retest prints at the follow-through
session's low — the level where sellers last exhausted. So:

1. The flush session is the window's lowest low (Dec 4: $52.10).
2. The predicted low is the next session's low (Dec 5: $52.97).
3. The line names both levels and the bounce's ceiling, so the call
   is checkable against the tape, not a feeling.
"""

import os

# Coinbase Exchange SOL/USD daily candles, newest data as of the build.
# (date, open, low, high, close) in USD.
DAILY = [
    ("2026-12-08", 59.10, 58.64, 60.63, 59.09),
    ("2026-12-07", 61.15, 58.89, 62.94, 59.10),
    ("2026-12-06", 56.56, 56.43, 62.95, 61.15),
    ("2026-12-05", 57.54, 52.97, 58.04, 56.57),
    ("2026-12-04", 68.65, 52.10, 69.76, 57.54),
    ("2026-12-03", 70.47, 62.24, 71.45, 68.65),
    ("2026-12-02", 72.41, 70.32, 73.65, 70.47),
]

SPOT = 59.10  # Coinbase ticker, 2026-12-08T15:19Z


def flush_session() -> tuple:
    """The capitulation session: the lowest low in the window."""
    return min(DAILY, key=lambda d: d[2])


def predicted_low() -> float:
    """The retest level: the low of the session after the flush."""
    flush_date = flush_session()[0]
    idx = [d[0] for d in DAILY].index(flush_date)
    # DAILY is newest-first, so the next session sits one slot earlier.
    return DAILY[idx - 1][2]


def bounce_ceiling() -> float:
    """Highest high of the sessions after the flush day."""
    flush_date = flush_session()[0]
    idx = [d[0] for d in DAILY].index(flush_date)
    return max(d[3] for d in DAILY[:idx])


def main() -> None:
    low = predicted_low()
    flush = flush_session()
    ceiling = bounce_ceiling()
    # Sanity guards on the shipped snapshot: the retest level must sit
    # under spot, above the flush low itself, and the bounce ceiling
    # must sit over spot — otherwise the snapshot is stale or corrupt
    # and the call would be nonsense.
    assert flush[2] < low < SPOT < ceiling, (flush[2], low, SPOT, ceiling)
    flush_label = f"Dec {int(flush[0][8:10])}"
    line = (
        f"SOL bottoms at ${low:,.2f} in the next 24 hours: the "
        f"{flush_label} capitulation low of ${flush[2]:,.2f} gets "
        f"retested, and every bounce since has died under ${ceiling:,.2f}."
    )
    assert 1 <= len(line) <= 180, len(line)
    assert line == line.strip() and "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
