#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry writer.

Writes one short English Bitcoin outlook to /output/entry.txt.
All figures are live market data fetched on 7 December 2026
(CoinGecko): BTC $47,898, +8.9% in 24h, 24h range $43,426-$47,911,
30-day range $43,042-$75,776, all-time high $126,080 on 6 Oct 2025.
The text is self-contained: no network access at run time.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,898 on 7 December 2026, up 8.9% in a day "
    "after touching $43,426 - but still 37% below its 30-day open of "
    "$75,776 and 62% under the 6 October 2025 high of $126,080. Christmas "
    "came early, and it brought coal: the 43% one-month fall flushed "
    "leverage on a $46bn volume day, bouncing off the $43k low - "
    "capitulation, not a slow bleed. Three drivers decide Christmas Day: "
    "ETF flows (renewed inflows are the clearest upside trigger), "
    "post-halving supply (the April 2024 halving cut issuance to 450 "
    "BTC/day), and December's tug-of-war: tax-loss selling vs thin holiday "
    "books. Assumes no fresh forced selling and ETF outflows stall. Wrong if "
    "BTC closes a day under $43,000, or ETF outflows top $500m in a week. "
    "Call: $52,000 on 25 December 2026, range $45,000-$58,000, confidence 55%."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
