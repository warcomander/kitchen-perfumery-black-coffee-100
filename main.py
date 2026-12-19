"""Black Coffee 100: whole grams only, coffee-vanilla leads.

Writes one short DIY perfume recipe (at most 1000 characters) to
/output/entry.txt. An original inspired-by Black Opium blend for one
100g bottle where every fragrance oil is a whole gram a beginner can
weigh on any kitchen scale: a pear-pink pepper top, a black
coffee-jasmine-orange blossom heart, and a vanilla-patchouli-cedar
base, 20g oils + 80g perfumer's alcohol (20% fragrance),
tare-between-layers mixing so each layer checks itself, 21-day
maceration, and one patch-test safety note.
"""

import os

RECIPE = (
    "BLACK COFFEE 100 — whole grams only, coffee-vanilla leads\n"
    "Original inspired-by recipe, not the proprietary formula. One 100g "
    "bottle, kitchen scale; buy single-note fragrance oils in these names.\n"
    "TOP 4g: pear 3g, pink pepper 1g\n"
    "HEART 8g: black coffee 4g, jasmine 2g, orange blossom 2g\n"
    "BASE 8g: vanilla 5g, patchouli 2g, cedar 1g\n"
    "Perfumer's alcohol 80g. Oils 20g + alcohol 80g = 100g (20% fragrance).\n"
    "1) Tare bottle. Base oils (8g), tare; heart (8g), tare; top (4g). "
    "Each layer checks itself; no decimals, no maths.\n"
    "2) Add alcohol to 100g total. Cap, shake 30 seconds, label date, "
    "keep from flames.\n"
    "3) Macerate 21 days dark, shake daily week one. Pear sparkles, "
    "coffee-jasmine heart, vanilla-patchouli drydown. Harsh? Rest 7 days.\n"
    "Patch test: 1 spray inside elbow, wait 24h; do not wear if it "
    "itches or reddens."
)

NOTES = [
    "pear", "pink pepper", "black coffee", "jasmine",
    "orange blossom", "vanilla", "patchouli", "cedar",
]

LAYER_GRAMS = {"top": 3 + 1, "heart": 4 + 2 + 2, "base": 5 + 2 + 1}


def check_recipe(text):
    assert LAYER_GRAMS == {"top": 4, "heart": 8, "base": 8}
    assert sum(LAYER_GRAMS.values()) + 80 == 100
    assert 1 <= len(text) <= 1000, len(text)
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note
    for marker in ["100g", "80g", "macerate 21 days", "patch test"]:
        assert marker in lowered, marker
    return text


def main():
    check_recipe(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
