"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Writes one short DIY perfume recipe, inspired by Coco Mademoiselle's
public notes, to /output/entry.txt.
"""

import os

RECIPE = """Weekend Coco: a 10 ml inspired-by blend, built upside down
You need: 10 ml spray bottle, perfumer's alcohol (or 190-proof vodka), pipette, oils below.
Base first, straight into the bottle: patchouli 4 drops, vetiver 2, vanilla 3, white musk 4. Roll the bottle between your palms; this dark, sweet floor is what lasts on skin.
Heart next: May rose 5 drops, jasmine 4, lychee 2. Roll again; it should smell like flowers over warm earth.
Top last, so it stays bright: Sicilian orange 6 drops, bergamot (bergapten-free, sun-safe) 5.
Fill to the neck with alcohol, cap, and shake 10 seconds. Rest overnight in a dark cupboard; no long maceration, wearable tomorrow and rounder by the weekend.
Spray once on each wrist: citrus sparkles first, then rose and lychee, then the patchouli-vanilla-musk hug."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
