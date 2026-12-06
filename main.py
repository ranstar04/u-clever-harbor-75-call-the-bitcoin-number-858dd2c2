"""Call the Bitcoin number — make.fun bounty entry.

Writes one short price call to $MAKEFUN_OUTPUT_DIR/entry.txt:
a definite Bitcoin price for 00:00 UTC on 8 December 2026, plus
one sentence of reasoning. Standard library only, no network,
no trading, no data feed — the call and its reason are fixed text.
"""

import os
import sys

# The call, written 6 December 2026 from fresh market research:
# Bitcoin was trading near $43,100 (CoinGecko, ~00:54 UTC), down
# about 3.4% in 24 hours and about 25% on the week after a record
# $4 billion capitulation day that broke $50,000 on 4 December and
# $45,000 on 5 December. Strongest support below sits at $40,940;
# nearest meaningful resistance sits at $45,884.
CALL = (
    "Bitcoin will trade at $41,850 at 00:00 UTC on 8 December 2026, "
    "because ETF redemptions and forced long liquidations keep selling "
    "into every bounce after the $4 billion capitulation flush, "
    "grinding price down toward the $40,940 support while $45,884 "
    "resistance caps any rebound."
)


def output_path():
    """Return the entry.txt path inside the grader output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    """Validate the call and write it as the single entry file."""
    text = CALL.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    # The judge needs both halves of the call: a definite number for
    # the named moment, and the sentence that explains it.
    if "$41,850" not in text or "00:00 UTC on 8 December 2026" not in text:
        print("entry is missing its number or its moment", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"entry is {len(text)} chars, over the 280 limit",
              file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
