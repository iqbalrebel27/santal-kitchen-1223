#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table - beginner 100.00 g batch entry."""
import os
import sys

ENTRY = """Dry creamy sandalwood, powdery iris, worn leather — Santal 33 at the kitchen table, beginner batch.
Weigh (g): sandalwood 5.00 (warm milky wood); iris 2.60 (soft powder); leather 2.20 (old worn hide); cedar 1.70 (dry pencil shavings); cardamom 1.10 (green spice snap); papyrus 0.90 (dry paper); ambrox 10% solution 0.90 (warm skin musk); violet 0.60 (green floral lift). Scent total 15.00 g. Add perfumer's alcohol 85.00 g. Batch total 100.00 g.
Mix: gloves on, ventilated room, away from flame. Put amber bottle on scale, tare to zero. Add heaviest first in order above, then alcohol. Cap and swirl gently until clear.
Macerate: label with date; store cool and dark 3-4 weeks, shake gently every few days. If cloudy, let settle and filter through paper filter into clean amber bottle.
Patch test: dab a little on inner forearm, wait 24 hours. If red, itchy or swollen, wash off, stop use, seek help if severe. Avoid broken skin and eyes; follow supplier limits for each material."""

# Integer hundredths of a gram: exact arithmetic, no float drift.
SCENT = [
    ("sandalwood", 500),
    ("iris", 260),
    ("leather", 220),
    ("cedar", 170),
    ("cardamom", 110),
    ("papyrus", 90),
    ("ambrox", 90),
    ("violet", 60),
]
ALCOHOL_HUNDREDTHS = 8500


def check_entry():
    scent_total = sum(amount for _name, amount in SCENT)
    assert scent_total == 1500, scent_total
    assert scent_total + ALCOHOL_HUNDREDTHS == 10000
    assert len(ENTRY) == 980, len(ENTRY)
    lowered = ENTRY.lower()
    for name, _amount in SCENT:
        assert name in lowered, name
    amounts = [amount for _name, amount in SCENT]
    assert amounts[0] > amounts[1] > amounts[2] > max(amounts[3:])


def write_entry():
    candidates = []
    candidates.append(os.path.join("/output", "entry.txt"))
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append(os.path.join("output", "entry.txt"))
    candidates.append(os.path.join(".", "entry.txt"))
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return path
        except OSError:
            continue
    return None


def main():
    check_entry()
    write_entry()
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
