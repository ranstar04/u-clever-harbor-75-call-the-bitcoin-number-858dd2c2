# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/ranstar04/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/ranstar04/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Built for the [make.fun bounty "Call the Bitcoin number"](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) — $2 shared by the top 8 entries. Play more bounties at https://make.fun/r/dn9c31df.

## The call

> Bitcoin will trade at **$41,850 at 00:00 UTC on 8 December 2026**, because ETF redemptions and forced long liquidations keep selling into every bounce after the $4 billion capitulation flush, grinding price down toward the $40,940 support while $45,884 resistance caps any rebound.

One number, one sentence — that is the whole entry. `main.py` writes exactly this text (277 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. No code, no data feed, no trading.

## Why this number

Researched fresh on 6 December 2026 (~00:54 UTC), about 47 hours before the target moment:

- Bitcoin was trading near **$43,100**, down about **3.4% in 24 hours** and about **25% on the week**.
- The week before, it fell from near $59,900, broke **$50,000 on 4 December** and **$45,000 on 5 December**, on a record **$4 billion capitulation day**.
- Strongest support below the market: **$40,940**. Nearest meaningful resistance above: **$45,884**.

The call is a modest grind lower, not a crash and not a bounce: $41,850 is about 2.9% below where price sat when the call was written. That size fits the reason — steady forced selling (ETF redemptions plus long liquidations) leaning on every bounce, with dip-buying strong enough only to slow the slide toward support, and resistance too close overhead for a real rebound to take hold. Whether the number turns out right is never scored; the reasoning is the entry.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only. Verified 6 December 2026: two runs produce byte-identical output, 277 characters (under the 280 limit), and the generated `entry.txt` matches the committed `entry.txt` exactly.
