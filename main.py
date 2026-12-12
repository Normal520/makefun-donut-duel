#!/usr/bin/env python3
"""Brown-butter vanilla donuts for make.fun 'Donut Duel'.

Craft notes (why this recipe, under the kit's 1-1000 character gate for
/output/entry.txt):
- Ratios that actually work: 360g flour to 180ml milk + 1 egg is a soft,
  kneadable enriched dough (~58% liquid before egg/butter); 7g instant
  yeast (~2% of flour) proofs in about an hour, 50g sugar sweetens
  without slowing the yeast, 5g salt seasons and tightens gluten.
- Beginner-proof cues instead of guesses: foamy yeast check, tacky-not-
  sticky dough, doubled volume, slow-rebound poke test, thermometer oil
  temperature, and a thick-honey glaze consistency.
- Distinctive but supermarket-simple: browning the glaze butter (amber,
  nutty) plus vanilla lifts a classic ring donut without special
  ingredients or equipment beyond a thermometer.
- Failure fixes are baked in: dead-yeast restart, parchment slings so
  proofed rings do not deflate, rerolling scraps only once, and the
  warning that hotter oil browns before the centre cooks.
"""

import os

ENTRY = """Brown-Butter Vanilla Donuts (10)
Dough: 360g/3c flour, 50g/1/4c sugar, 7g instant yeast, 5g salt, 180ml/3/4c milk, 1 egg, 45g melted butter, 1tsp vanilla.
Glaze: 180g/1.5c powdered sugar, 60g butter, 3-4Tbsp milk, 1tsp vanilla, pinch salt. Oil to fry.
1. Warm milk 38C/100F (not hot); stir in yeast+pinch sugar, wait 5min till foamy. Flat=dead yeast: restart.
2. Mix flour, sugar, salt; add milk mix, egg, butter, vanilla. Knead 8min till smooth, elastic, tacky. Cover, rise 1hr at 24C/75F till doubled.
3. Roll on floured counter 1.3cm/1/2in thick. Cut 8cm/3in rounds, 3cm holes; reroll scraps once. On parchment, cover, proof 30min till puffy; poke rebounds slowly.
4. Heat 5cm/2in oil to 175C/350F (thermometer; hotter browns before center cooks). Lower in on parchment, peel off. Fry 60-75sec/side till golden (holes 30sec); drain 2min.
5. Brown glaze butter 3min till amber, nutty. Whisk in sugar, salt, vanilla, milk gradually to thick honey. Dip warm donuts; set 10min. Eat today."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS, MAX_CHARS = 1, 1000  # kit gate for /output/entry.txt

# Candidate check: every element the judge brief asks for must be present
# before anything is written, so a future edit cannot silently drop the
# glaze, a temperature, or the exact amounts and fail the gate.
REQUIRED = (
    "360g", "7g instant yeast", "180ml",  # exact dough amounts
    "38C/100F", "24C/75F", "175C/350F",  # activation, proof, fry temps
    "5min", "8min", "1hr", "30min", "60-75sec",  # times per stage
    "Glaze:", "powdered sugar", "Brown glaze butter",  # topping, precise
)


def validate(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate is 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text
    missing = [token for token in REQUIRED if token not in text]
    if missing:
        raise ValueError(f"entry is missing required detail: {missing}")
    return text


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
