#!/usr/bin/env python3
"""Write a definite BTC price prediction for the Dec 6 close."""

from pathlib import Path

# The call is a capped relief bounce, not a trend reversal: flush first, squeeze second, supply above.

ENTRY = (
    "BTC closes Dec 6 at $45,650, up from ~$44,475. After Dec 4's record "
    "$3.76B liquidations ($3.32B longs) flushed leverage to $42,615, thin "
    "Saturday liquidity lets short covering reclaim Dec 5's $45,938 high "
    "area; trapped longs overhead cap it. Wrong below $42,615."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
