# SPDX-License-Identifier: MIT
"""Write the one-line Bitcoin price call for the make.fun entry gate.

One exact dollar figure for Friday Dec 18 plus one dated reason:
the Bank of Japan decision that morning. No range, no hedging.
"""
import os

LINE = (
    "Bitcoin: $46,850 on Friday, Dec 18: a Bank of Japan hike to 1.50% "
    "that morning drains yen liquidity and ends this thin short-covering bounce."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE and LINE == LINE.strip(), "one clean line"
    assert "$46,850" in LINE and "Dec 18" in LINE, "exact price and date"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
