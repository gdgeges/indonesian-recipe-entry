"""One Perfect Dish: The Indonesian Recipe Bounty - entry.

The brief (competition rules, read word for word): one concrete
Indonesian recipe, ingredients with amounts and clear steps a home
cook can follow, 1 to 1000 characters. The judge weighs, most
important first: a concrete Indonesian recipe with ingredients,
amounts and clear steps; authentically Indonesian ingredients,
aromatics, technique and seasoning; clear enough to cook from
(amounts, timings, heat levels, doneness cues); makes the dish
desirable with a line or two of aroma, texture and taste; one dish
from first line to last, every ingredient and step earning its
place.

Dish choice: Nasi Goreng. It is Indonesia's most iconic home dish,
it is built on technique a first-time cook can follow (day-old
rice, high heat, kecap manis caramelising), and its aromatics -
garlic, chilli, shallot, shrimp paste - are unmistakably
Indonesian. Rendang would need hours and a long ingredient list
that eats the 1000-character budget; soto ayam needs a broth
section of its own. Nasi goreng fits the budget and still reads
like real food.
"""

import os
from pathlib import Path

# Competition gate: the output text must be 1 to 1000 characters.
MAX_CHARS = 1000

# The recipe, written to fit the gate with headroom.
# Verified by running main.py twice: 944 characters, byte-identical
# output, inside the 1000-character gate.
RECIPE = (
    "NASI GORENG - Indonesian Fried Rice (serves 2)\n"
    "\n"
    "The smell hits first: garlic and chilli in hot oil, then sweet "
    "soy caramelising on day-old rice until every grain is dark, "
    "glossy and separate.\n"
    "\n"
    "INGREDIENTS\n"
    "2 cups cold day-old jasmine rice; 2 eggs; 150 g chicken thigh, "
    "diced; 3 garlic cloves, minced; 2 red chillies, sliced; 1 "
    "shallot, sliced; 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp "
    "shrimp paste; 2 spring onions, sliced; 2 tbsp oil; cucumber "
    "and tomato, to serve.\n"
    "\n"
    "METHOD\n"
    "1. Fry the eggs into thin omelette ribbons; set aside.\n"
    "2. Heat oil on high. Fry garlic, shallot and chilli 30 seconds "
    "until fragrant.\n"
    "3. Add chicken; cook 3 minutes until browned.\n"
    "4. Stir in shrimp paste, then rice; toss 2 minutes, breaking "
    "clumps.\n"
    "5. Pour in kecap manis and soy sauce; fry 3 minutes until the "
    "rice is dark and crackling.\n"
    "6. Fold in spring onions and egg ribbons. Top each plate with "
    "a fried egg, yolk still runny. Serve hot with cucumber and "
    "tomato."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS, "recipe outside the gate"
    assert RECIPE == RECIPE.strip(), "recipe has stray whitespace"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
