#!/usr/bin/env python3
"""Entry for BTC Tomorrow: The Sharpest One-Line Call.

Writes the exact one-line prediction to entry.txt with no trailing
newline, honouring MAKEFUN_OUTPUT_DIR when it is set.
"""

import os
from pathlib import Path

ENTRY_TEXT = "BTC closes tomorrow at $48,240: spot ETFs absorb the weekend's thin books after Friday's $145M inflow, squeezing shorts who sold the $45,620 wick."


def main() -> None:
    if not ENTRY_TEXT or "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("Entry must be a non-empty single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
