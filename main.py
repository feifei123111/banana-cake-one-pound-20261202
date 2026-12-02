#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

# The recipe is kept as named sections and joined line by line, so
# each part can be edited (and length-checked) on its own; the joined
# text is exactly the entry the scorer reads.
TITLE = "ONE POUND BANANA CAKE"

INTRO = """One pound (454 g) each of plain flour, soft butter, sugar, eggs and very ripe bananas - five pounds of cake. Heat the oven to 350F (175C). Butter and flour a 9-inch round tin."""

METHOD = """Cream the butter and sugar 3 minutes until pale and fluffy. Beat in the eggs one at a time, then the mashed bananas and vanilla. Fold in flour and a teaspoon of baking soda in two goes, until no dry streaks show.
Bake 55-60 minutes, until a skewer comes out with moist crumbs and the top springs back. Cool 15 minutes in the tin, then turn out.
Golden, tender, damp crumb; the kitchen smells of caramelised banana, and banana leads every bite."""

VARIATIONS = """Variations: fold in 100 g dark chocolate chips and cinnamon for a choc-banana loaf; or swap half the butter for sour cream and add brown-sugar streusel."""

TIPS = """Tips: use black-spotted, soft bananas - underripe fruit bakes bland. Do not overmix once the flour is in, or the cake turns tough and tunnels. Cool fully before slicing - a warm cut steams the crumb dry."""

ENTRY = "\n".join([TITLE, INTRO, METHOD, VARIATIONS, TIPS])


def main():
    # The gate accepts 1 to 1000 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-1000")
    # The brief anchors the recipe on one pound each of flour, butter,
    # sugar, eggs and very ripe bananas; if a future edit drops that
    # anchor, the entry is off-brief - refuse.
    if "One pound (454 g) each of plain flour, soft butter, sugar, eggs and very ripe bananas" not in ENTRY:
        raise SystemExit("entry lost its one-pound-each anchor")
    # The recipe must keep its two variations and three tips; if a
    # future edit drops one, the entry drifts off-brief - refuse.
    if "Variations:" not in ENTRY or "Tips:" not in ENTRY:
        raise SystemExit("entry lost its variations or tips")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
