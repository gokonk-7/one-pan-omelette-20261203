"""Write the crispy-edged telur dadar omelette recipe to /output/entry.txt.

The recipe is a complete one-pan omelette: exact amounts for the eggs,
fillings and extras, step-by-step cooking with times and heat, two
variations and three tips for a fluffy, golden omelette that never turns
rubbery. Plain ASCII text, 1-1000 characters.

Deterministic, no network, no secrets, no dynamic imports, reads nothing
outside this repository.
"""

import os

ENTRY = (
    "CRISPY TELUR DADAR OMELETTE\n"
    "\n"
    "You need: 3 large eggs, 1/2 tsp salt, 1/4 tsp pepper, "
    "1 spring onion, 1 chilli (optional), 2 tbsp oil, 1 tsp butter, "
    "1 tbsp coriander.\n"
    "\n"
    "1. Whisk eggs, salt and pepper 30 seconds until frothy; stir "
    "in the onion and chilli.\n"
    "2. Heat oil and butter in a 20 cm pan on high for 1 "
    "minute, until foaming.\n"
    "3. Pour in the eggs; the edges puff at once. Cook 45 seconds on "
    "high, then turn to medium-low.\n"
    "4. Tilt the pan, lift the edges with a spatula so raw egg runs under, cook "
    "1 minute more until the top is just set.\n"
    "5. Fold in half, slide onto a warm plate, scatter the "
    "coriander, serve at once.\n"
    "\n"
    "Variations: (1) Prawn and garlic: add 4 cooked prawns, 1 minced "
    "garlic clove. (2) Sweetcorn and cheese: add 2 tbsp sweetcorn, "
    "2 tbsp grated cheddar.\n"
    "\n"
    "Tips: (1) Hot oil makes the lacy golden edge; a cool pan makes it "
    "pale and rubbery. (2) Lift it off while glossy; it "
    "finishes in its own heat. (3) Never press it down; pressing "
    "squeezes out the air and makes it tough."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "output", "entry.txt")


def main() -> None:
    text = ENTRY
    chars = len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= chars <= 1000, f"entry must be 1-1000 chars, got {chars}"
    text.encode("utf-8")  # must be valid UTF-8

    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        os.makedirs(os.path.dirname(FALLBACK_PATH), exist_ok=True)
        path = FALLBACK_PATH
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)

    print(f"wrote {path}: {chars} characters")


if __name__ == "__main__":
    main()
