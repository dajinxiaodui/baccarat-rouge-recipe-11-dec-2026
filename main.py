#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY inspired-by recipe to /output/entry.txt.
Original blend built from the public notes only; not the commercial formula.
Python 3.13, standard library only.
"""

import os

RECIPE = """Baccarat Rouge 540 at home — inspired-by eau de parfum, 10 ml

MATERIALS (from a perfumery supplier; saffron threads from a spice shop): saffron absolute, jasmine sambac absolute, amberwood oil, ambergris tincture 3%, fir balsam absolute, cedarwood atlas, sugar cane absolute, ambroxan 10%, oakmoss absolute 10%, perfumer's alcohol, amber bottle, pipettes.

BLEND, base first (1 drop = 0.05 ml): cedarwood 4, fir balsam 3, oakmoss 10% 3, ambroxan 10% 6, sugar cane 3; amberwood 6, ambergris 4; jasmine 4, saffron 3 last. 36 drops = 1.8 ml concentrate.

DILUTE: top up with 8 ml perfumer's alcohol — 10 ml at about 18%, a wearable eau de parfum.

MACERATE: cap, shake gently, keep cool and dark for 4 weeks, shaking daily in week 1. The saffron-amberwood-balsam spine rounds out; if sharp, rest another week.

WEAR & STORE: patch-test one wrist first. 1-2 sprays on pulse points; it is strong, start with one. Store upright, away from heat and light; use within a year, not on broken skin."""

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
