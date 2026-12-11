#!/usr/bin/env python3
"""Write the home-dupe recipe for Baccarat Rouge 540 to entry.txt.

The recipe below is my own small-batch interpretation built from the
fragrance's published note list. This program simply saves that text,
unchanged, into the output folder the harness points at.
"""

import os
from pathlib import Path

# Percentages are by weight of concentrate and sum to 100; the ambrofix
# share is deliberately dominant because it carries both the ambergris
# and amberwood impressions in a home blend.
RECIPE = """Home dupe of Baccarat Rouge 540 from its public notes only (saffron, jasmine, amberwood, ambergris, fir resin, cedar) — not the real formula.
Concentrate, % by weight:
Ambrofix (ambroxan) 38 — ambergris/amberwood body
Hedione 22 — jasmine radiance
Iso E Super 15 — woody velvet
Ethyl maltol 12 — burnt-sugar sweetness
Virginia cedarwood 5 — dry cedar
Jasmine sambac absolute 4 — floral heart, keep low
Fir balsam absolute 3.4 — resinous lift
Safranal 0.6 — leathery saffron top
Method: dissolve ambrofix and ethyl maltol in warm perfumer's alcohol (both crystallize cold), add the rest, seal, macerate dark 3-4 weeks shaking weekly. Dilute to 20% in ethanol for extrait strength, rest a week, coffee-filter any crystals.
Wear: two sprays max. It projects hard, lasts days on fabric, turns medicinal if overdone, and causes nose-blindness — don't respray because you stopped smelling it."""


def save_recipe(folder):
    """Save the recipe as entry.txt inside folder, mode 0644."""
    # Bounty gate: UTF-8 text of 1-1000 characters, not whitespace-only.
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be whitespace only"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_recipe(out_dir)


if __name__ == "__main__":
    main()
