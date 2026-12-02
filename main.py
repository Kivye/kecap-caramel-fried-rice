#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — Kecap-Caramel Fried Rice (993 chars)."""
import os

# Maximum allowed length of the entry text, in characters.
MAX_CHARS = 1000

TEXT = (
    "Kecap-Caramel Fried Rice: sambal, crispy shallots, lacy egg. Sauce: 3 tbsp kecap manis, 1 tbsp soy, " +
    "1 tsp fish sauce, 1 tsp rice vinegar, 1 tbsp sambal. Protein: 150 g chicken thigh, 2 eggs. Veg: 80 g " +
    "cabbage, 60 g carrot, 3 spring onions. Aromatics: 6 garlic cloves, 4 shallots, 2 chillies, 1 tsp " +
    "ginger. Cook: fry chicken in 1 tbsp oil, high heat, 4 min, set aside. Fry 1 egg 2 min in hot oil " +
    "until lacy, set aside. Smash garlic, shallots, chillies, ginger; fry 1 min on high heat. Add 400 g " +
    "cold rice, press flat, leave 2 min to char the bottom. Pour in sauce, toss 2 min. Fold in chicken, " +
    "cabbage, carrot, 1 beaten egg, cook 1 min. Variations: (1) Prawn: swap chicken for 150 g prawns, fry " +
    "2 min. (2) Green: swap cabbage for 80 g peas, finish with lime zest. Tips: (1) Cold day-old rice " +
    "only: warm rice steams and clumps. (2) Do not stir the first 2 min: the char is the smoke. (3) Sauce " +
    "in last, heat high: it caramelises, never soaks. It tastes like nasi goreng a dragon would queue " +
    "for."
)

def main():
    """Validate the recipe text and write it to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    char_count = len(TEXT.encode("utf-8"))
    assert 1 <= char_count <= MAX_CHARS, f"length {char_count} outside 1-{MAX_CHARS}"
    assert TEXT.strip(), "text is whitespace-only"
    assert TEXT == TEXT.strip(), "text must not start or end with whitespace"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {char_count} chars to {path}")

if __name__ == "__main__":
    main()
