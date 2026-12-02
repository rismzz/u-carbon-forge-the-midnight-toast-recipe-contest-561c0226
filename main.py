#!/usr/bin/env python3
"""Midnight Honey-Chilli Toast — one slice, four pantry ingredients.

Recipe: thick white bread + salted butter + honey + chilli flakes +
flaky sea salt. Hot butter melts into crisp toast, honey drizzles
over it, chilli and salt finish with a slow warm glow. Sweet, salty,
a little heat — the exact thing you want at midnight, ready in
3 minutes with no pan and no mess.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository. Gate: entry.txt is 1-600 characters, UTF-8,
not only whitespace.
"""

import os
from pathlib import Path

RECIPE = (
    "MIDNIGHT HONEY-CHILLI TOAST\n"
    "One thick slice of white bread, plus four pantry friends: salted "
    "butter, honey, chilli flakes, flaky sea salt.\n"
    "1. Toast the bread deep golden and crisp, about 2 minutes.\n"
    "2. Butter it thick while hot, so it melts into every crumb.\n"
    "3. Drizzle honey in slow zigzags over the butter.\n"
    "4. Scatter the chilli flakes and sea salt on top.\n"
    "Bite in: crunch, warm butter, honey's sweetness, then a slow "
    "chilli glow that makes you reach for another bite. No pan, no "
    "mess — ready in 3 minutes."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
