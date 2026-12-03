"""Write the deterministic Bitcoin forecast for the December 6 close.

Fit uses the supplied Kraken daily candles in UTC, observed December 3.
"""

from pathlib import Path

# Nov 20: high $62,550, close $58,806. Nov 21–Dec 2 closes hovered
# $58,866–$61,214, with $59,000 holding as support for two weeks.
# Dec 3: open $58,866, low $50,732 (-13.9% from open), now about
# $53,800, down 9.2% in 24h. The bounce is stalling under $54,000.
# $52,400 fits three days of post-flush drift toward $52,000, with broken
# $59,000 support now resistance. A daily close above $59,000 kills the call.
ENTRY_TEXT = "Bitcoin closes December 6 at $52,400. It flushed to $50,732 today, -9% in a day after sliding from $62,550 on Nov 20, and the bounce stalled under $54,000, with $59,000 flipped from support to resistance. Sellers still set the tape. Wrong if a daily close reclaims $59,000."


def main():
    # The December 6 close is the day after entries close (2026-12-05T14:20:00Z).
    # Enforce the bounty's 1 to 280 character gate before writing the forecast.
    assert len(ENTRY_TEXT) <= 280
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
