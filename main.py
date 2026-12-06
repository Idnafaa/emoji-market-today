#!/usr/bin/env python3
"""One emoji for the market today — writes exactly one emoji, no words.

The gate accepts UTF-8 text of 1 to 280 characters; the brief demands a
single emoji and nothing else. Picked against the live market on
2026-12-06: Bitcoin down about 27% in four days (from a $58,935 close on
Dec 2 to $43,168 this morning, Finnhub/Binance), through $50,000 for the
first time since August 2024, total crypto market cap shedding double
digits a day. It is a bloodbath — so the entry is a single drop of
blood: the whole day's story in one glyph, no caption needed.
"""

import os
from pathlib import Path

EMOJI = "\U0001FA78"  # drop of blood


def main() -> None:
    # Exactly one emoji and nothing else: no words, no newline.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(EMOJI) == 1, "entry must be a single emoji"
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")
    print("wrote 1 emoji")


if __name__ == "__main__":
    main()
