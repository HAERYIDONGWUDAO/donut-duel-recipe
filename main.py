#!/usr/bin/env python3
"""Donut recipe entry: the full recipe, written to /output/entry.txt."""
import os

ENTRY = """Brown Butter Vanilla Glazed Donuts (makes 12)

Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g fine salt, 240ml warm milk (40C), 2 eggs, 60g soft butter, 1 tsp vanilla.
Glaze: 200g icing sugar, 45ml milk, 30g brown butter, 1 tsp vanilla, pinch salt.

1. Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; knead 5 min. Add butter, knead 6-8 min until smooth and elastic.
2. Cover, rise 60-75 min until doubled. Roll to 1.5cm thick, cut 8cm rounds with 3cm holes.
3. Proof on floured parchment 30 min until puffy. Heat neutral oil to 175C.
4. Fry 60-75 seconds per side until deep golden; drain on a rack 5 min.
5. Whisk glaze until pourable. Dip warm donuts, let set 10 min. Eat same day; reheat 8 seconds in microwave."""
LIMIT = 3000  # full recipe with room for the glaze


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > LIMIT:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {LIMIT}")
    return cleaned


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
