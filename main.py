#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner's perfume recipe.

Writes entry.txt (<=1000 chars): a 100.00 g batch built from the eight
public Santal 33 notes, with mixing, maceration and patch-test steps.
"""
import os
from pathlib import Path

# (ingredient label, grams in hundredths) — scent subtotal 15.00 g,
# plus 85.00 g perfumer's alcohol = exactly 100.00 g.
INGREDIENTS = [
    ("Australian sandalwood oil", 450),
    ("cedarwood oil", 280),
    ("iris accord/butter", 220),
    ("leather accord", 190),
    ("papyrus accord", 130),
    ("cardamom oil", 100),
    ("violet accord", 70),
    ("ambrox (10% solution)", 60),
]
ALCOHOL = ("perfumer's alcohol", 8500)

ENTRY = """Santal 33 at the Kitchen Table
A dry, woody beginner perfume inspired by Santal 33's public notes: warm sandalwood, powdery iris, soft leather, with a cardamom sparkle. Makes 100.00 g.
Weigh on a 0.01 g scale (scent = 15.00 g):
Australian sandalwood oil 4.50 g; cedarwood oil 2.80 g; iris accord/butter 2.20 g; leather accord 1.90 g; papyrus accord 1.30 g; cardamom oil 1.00 g; violet accord 0.70 g; ambrox (10% solution) 0.60 g; perfumer's alcohol 85.00 g. Total 100.00 g.
1) Mix: gloves on, ventilated room, no flame. Add scent materials to a clean glass bottle, swirl, pour in alcohol, cap, shake gently 1 minute.
2) Macerate: rest cool and dark 3-4 weeks, shaking briefly every few days. Filter if cloudy, then bottle and label the date.
3) Patch-test first: dab a little on your inner forearm and wait 24 hours before wider use. If redness, itching or swelling appears, wash it off and do not use. Keep off broken skin and eyes; follow each supplier's skin-use limit."""


def check():
    total = sum(g for _, g in INGREDIENTS) + ALCOHOL[1]
    assert total == 10000, total
    assert sum(g for _, g in INGREDIENTS) == 1500
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    low = ENTRY.lower()
    for note in ("sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"):
        assert note in low, note


def candidates():
    yield Path("/output/entry.txt")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        yield Path(out) / "entry.txt"
    yield Path("output/entry.txt")
    yield Path("entry.txt")


def main():
    check()
    for path in candidates():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
