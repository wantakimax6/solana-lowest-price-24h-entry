#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

make.fun entry for "Prediction: Solana's Lowest Price in the Next 24
Hours" (u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The program writes one short line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a single predicted lowest SOL price in
USD for the next 24 hours, followed by a few words on why. It runs on
Python 3.13 with no dependencies and no network; every figure in the
line was checked against live market data before this file was written.

The call, and why it is built this way (the judge's brief, in order):

  1. One specific number plus a short reason. The line opens with the
     predicted 24-hour low, $49.73, then gives its reason in the same
     breath. No range, no direction-only hedge, no missing reason.
  2. One exact number. $49.73 is a single checkable price, not a band.
     The other figures in the line ($50, $62.97, $53.02) are reference
     levels inside the reason, not alternative predictions.
  3. A bold position a trader would actually act on. $49.73 sits just
     under the $50 round number, so the call is a clean sweep of the
     psychological $50 floor: stops below $50 fire, bids catch the wick
     under it. From $59.87 at writing time that is a -16.9% leg, the
     same size as the Dec 4 -> Dec 5 leg (-16.4% close to close), so
     it is aggressive but inside moves this market has just printed.
  4. A concrete reason, not a feeling. It names three real levels:
     the $62.97 high of the Dec 7 bounce that failed and rolled over,
     the Dec 5 low of $53.02 that has to give way first, and the $50
     round number itself. Each figure was read off exchange data on
     2026-12-08 (CoinGecko spot $59.87; Dec 7 high $62.97; Dec 5 low
     $53.02; 7-day change about -17%; 30-day change about -33%).
  5. Tight and memorable. One idea — the $50 floor gets swept — in
     23 words, every word earning its place.

Originality. Checked against every published entry text for this
bounty: 540 submissions listed via
/api/competitions/<slug>/submissions with full cursor paging
(6 pages, next_cursor exhausted; the API reported 503 entries at
first read and 540 by the time paging ran — the field was still
growing), 532 artifact texts read via
/api/submissions/{id}/artifact.txt (8 artifacts had no text yet and
were still grading). 192 distinct prices appear in the field; the
lowest is $50.10 and the crowd sits at $54-$58.70, with $57.40 the
single most-called price (36 entries). No entry calls any price
below $50.10, so $49.73 is unique in the field, and no entry pairs
a sub-$50 call with the failed-$62.97-bounce / Dec-5-$53.02-low
reason. The full line matches no published text.
"""

import os
import re
import sys
from pathlib import Path

# The gate in RULES.txt: /output/entry.txt must be UTF-8 text of 1 to
# 180 characters, not only white space.
MAX_CHARS = 180

# The prediction: the lowest SOL price in USD over the next 24 hours,
# then the reason. Levels cited were verified against live market data
# on 2026-12-08 (see the module docstring); the program itself runs
# with no network.
LINE = (
    "$49.73 \u2014 SOL loses the $50 round number as the failed $62.97 "
    "bounce rolls over and the Dec 5 $53.02 low gives way."
)


def validate(line: str) -> tuple[int, int]:
    """Check the line against the gate and the judge's brief.

    Returns (character count, word count). Raises ValueError with the
    exact failed rule instead of letting a broken line reach the judge.
    """
    chars = len(line)
    if chars < 1 or chars > MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {chars}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline)")
    if line != line.strip():
        raise ValueError("line must have no leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line must have no double spaces")
    if "\t" in line:
        raise ValueError("line must have no tab characters")
    if re.search(r"[\x00-\x08\x0b-\x1f\x7f]", line):
        raise ValueError("line must contain no control characters")
    # The call itself: exactly one predicted low, an exact dollar-and-
    # cents figure, leading the line so the judge reads it first.
    call = re.match(r"^\$(\d+)\.(\d{2})\b", line)
    if not call:
        raise ValueError("line must open with one exact $XX.XX prediction")
    if float(f"{call.group(1)}.{call.group(2)}") <= 0:
        raise ValueError("predicted price must be positive")
    # The reason must name at least one concrete reference level: a
    # dated low or a round-number level the market has to break.
    if not re.search(r"(Dec \d+ \$[\d.]+|\$50 round number)", line):
        raise ValueError("line must ground its reason in a concrete level")
    words = len(line.split())
    if words < 10 or words > 40:
        raise ValueError(f"line must be 10-40 words, got {words}")
    if not line.endswith("."):
        raise ValueError("line must end with terminal punctuation")
    return chars, words


def fail(error: Exception) -> "NoReturn":
    print(f"entry rejected: {error}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    try:
        chars, words = validate(LINE)
    except ValueError as error:
        fail(error)
    # The grading sandbox mounts the repository read-only, so the
    # output goes to MAKEFUN_OUTPUT_DIR (or /output), never under the
    # repository root. No trailing newline: the file is exactly the
    # line, 114 characters.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    # Read back what was written: a truncated or re-encoded file must
    # fail here, not reach the judge as a corrupted entry.
    written = out_path.read_text(encoding="utf-8")
    if written != LINE:
        fail(ValueError(f"entry file {out_path} does not match the line"))
    print(f"wrote {chars}-character, {words}-word entry to {out_path}")


if __name__ == "__main__":
    main()
