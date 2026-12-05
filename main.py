"""Rapid BTC Call Sprint -- make.fun entry.

Writes the one-line Bitcoin price call to /output/entry.txt and prints it.
The call is anchored to the live CoinGecko price at build time
(2026-12-05 10:23 Taipei: BTC $44,320, -15.1% in 24h, after the drop
below $46,000): one direction, one level, one timeframe, one signal.
"""

import os

ENTRY = "BTC $44,320: the flush isn't done \u2014 forced selling drags it to $42,000 within 48 hours as ETF outflows and liquidations cascade."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate requires UTF-8 text of 1-160 characters, not only whitespace,
    # with no trailing newline inflating the count.
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if entry != ENTRY:
        raise ValueError("entry must not need trimming")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
