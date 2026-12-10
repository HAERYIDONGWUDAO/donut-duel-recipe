from pathlib import Path
ENTRY = 'Brown Butter Vanilla Glazed Donuts (makes 12)\n\nDough: 500g bread flour, 60g sugar, 7g instant yeast, 5g fine salt, 240ml warm milk (40C), 2 eggs, 60g soft butter, 1 tsp vanilla.\nGlaze: 200g icing sugar, 45ml milk, 30g brown butter, 1 tsp vanilla, pinch salt.\n\n1. Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; knead 5 min. Add butter, knead 6-8 min until smooth and elastic.\n2. Cover, rise 60-75 min until doubled. Roll to 1.5cm thick, cut 8cm rounds with 3cm holes.\n3. Proof on floured parchment 30 min until puffy. Heat neutral oil to 175C.\n4. Fry 60-75 seconds per side until deep golden; drain on a rack 5 min.\n5. Whisk glaze until pourable. Dip warm donuts, let set 10 min. Eat same day; reheat 8 seconds in microwave.'
LIMIT = 4000
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and len(ENTRY) > 200
    main()
