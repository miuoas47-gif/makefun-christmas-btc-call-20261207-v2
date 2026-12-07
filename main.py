#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes forecast.md to $MAKEFUN_OUTPUT_DIR (default: ./output).

Stdlib only. No arguments, no network, no clock, no randomness:
the output is byte-identical on every run.
"""

import os
import stat
import sys

FORECAST = """# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

**Call: Bitcoin closes Christmas Day 2026 (25 December) at $46,000.**
**Range: $41,000 - $52,000. Confidence: 50%.**

Grounding date: 7 December 2026, about 13:00 UTC. All prices are BTC/USD
spot. This is a forecast, not investment advice.

## Where BTC stands now

Bitcoin trades at roughly $48,000 at midday UTC on Monday 7 December 2026
(CoinGecko about $48,284 at 06:51 UTC; Binance/Finnhub about $46,935 at
12:55 UTC; Coinbase about $47,559 at 10:47 UTC). That is up about 10% in
24 hours, and about 17-18% above Saturday's low near $40,810 - the lowest
print since January 2024 (CoinDesk, 7 December 2026).

The bounce is a relief rally inside a rout, not a trend reversal yet:

- The week just ended was Bitcoin's worst since June 2022, down roughly
  23% (CoinDesk, 7 December 2026). Seven-day change is about -20%;
  30-day about -37%; year-to-date about -46% (CoinGecko via
  Blockchainreporter, 7 December 2026).
- Daily closes tell the story of the crash and the snap-back: 4 December
  $45,500 after an intraday low of $42,000; 5 December $43,079; 6 December
  $46,429, up 7.8% - the largest one-day gain in CoinGecko's 220-day
  series of closes (Blockchainreporter, 7 December 2026). The bounce
  faded intraday on Monday: Finnhub's Binance quote printed $46,935 at
  12:55 UTC, below the morning's $48,284, a first sign the squeeze is
  losing steam rather than gathering buyers.
- About $498 million of crypto positions were liquidated in the 24 hours
  to 03:00 UTC, 60% of them shorts (Blockchainreporter, 7 December 2026).
  The move is still driven by shorts covering rather than spot buying
  (CoinLab daily brief, 7 December 2026). A squeeze can reverse as fast
  as it ran.
- The 7-day range going into today was $42,899-$61,243, with a midpoint
  of $52,071 (AltVerdict, 7 December 2026). Today's intraday high so far
  is about $48,737 (Coinbase). Resistance sits at $48,600-$50,000; below,
  support is $43,000-$45,000, then the $40,800 low.

## The drivers that actually matter into Christmas

1. **The Federal Reserve, 9 December.** The Fed is all but certain to
   hike at its 9 December meeting (CoinLab, 7 December 2026). A hike two
   days from now is a fresh headwind for risk assets right as a
   short-squeeze bounce is trying to hold. Expect the bounce to stall or
   sag into the decision, then stabilise only if the statement is not
   more hawkish than priced.
2. **The quantum scare is fading, not gone.** Fears that quantum
   computing threatens Bitcoin's encryption drove part of the sell-off;
   AI firms have now played down the encryption threat and the fear is
   easing (CoinDesk, 7 December 2026). That removes a tail risk that was
   pushing prices down, but it does not create new buyers by itself.
3. **Thin, tired year-end tape.** Eighteen days remain to Christmas.
   Holiday liquidity thins out, year-end tax-loss selling and de-risking
   continue, and there is no scheduled catalyst after the Fed until the
   new year. Thin books amplify moves in both directions, which widens
   the plausible range rather than lifting the centre.
4. **No spot-demand confirmation.** Until spot buying replaces short
   covering, every rally is borrowed. The base case is therefore a
   bounce that fades, not a V-shaped recovery to the $61,000 area seen a
   week ago.

## The case for $46,000

The point estimate is the centre of the post-crash range, trimmed for the
Fed headwind. The crash low is $40,800 and the 7-day midpoint is $52,071;
their midpoint is about $46,400. The squeeze has already carried price
back to about $48,000, above that centre, but it is built on short
covering, and a hike lands in two days. A modest drift back down toward
the range centre, settling just below it at $46,000, is the single most
likely path: the panic low holds, the $50,000 level does not break on
spot demand, and Christmas arrives with Bitcoin consolidating after the
worst week since 2022.

- **Bull case ($52,000 top of range):** the Fed hikes but sounds done,
  spot buyers step in above $50,000, and thin holiday liquidity lifts a
  Santa rally toward the 7-day midpoint of $52,071.
- **Bear case ($41,000 bottom of range):** the bounce fails at $48,600-
  $50,000 resistance, the hike spooks risk, and price retests the
  $40,800 low. A clean break of that low would open much lower, but
  after a 23% weekly fall the sellers are largely exhausted, so the
  range bottom is set just above the low at $41,000.
- **Why 50% confidence, not higher:** the range spans about 24% top to
  bottom. With a Fed meeting, a squeeze-driven bounce and holiday
  illiquidity all inside the next 18 days, the distribution is wide and
  honest about it. A higher confidence would pretend the last week's
  23% swing had not happened.

## Summary

Bitcoin is bouncing, not recovering: $48,000 after a $40,810 low, a 23%
week, a squeeze not a spot bid, and a near-certain Fed hike on 9 December.
The likeliest Christmas Day close is $46,000, inside a $41,000-$52,000
range, at 50% confidence.

Sources: CoinDesk (7 Dec 2026, two market reports); Blockchainreporter
bitcoin price page (7 Dec 2026, 05:31 UTC check); CoinGecko via CoinStats
(7 Dec 2026, 06:51 UTC); Finnhub BTC/USDT (7 Dec 2026, 12:55 UTC);
CoinLab daily brief (7 Dec 2026); AltVerdict BTC levels (7 Dec 2026).
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "forecast.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Self-check: the forecast must state the point call, the range and
    # the confidence, or the run has produced a broken deliverable.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    for required in ("$46,000", "$41,000", "$52,000", "50%"):
        if required not in written:
            print(f"forecast.md is missing {required}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
