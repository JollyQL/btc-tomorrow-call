"""Write one BTC tomorrow call to /output/entry.txt.

Gate: 1 to 160 characters, one sentence, an exact BTC/USD closing
price for tomorrow plus the one catalyst that gets it there, with
conviction and no hedging. At writing, BTC trades near $46,500 after
losing $48,000 support, so the call follows the break: ETF redemptions
force liquidations under the $46,200 low and buyers wait lower.
"""

import os

LINE = (
    "BTC closes tomorrow at $44,850: spot-ETF redemptions force "
    "liquidations under $46,200, and dip-buyers wait for $45,000 to clear first."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
