#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the recipe to /output/entry.txt.

Deterministic, no network, no secrets: the recipe text is embedded below.
The grader runs this program in a sandbox and reads /output/entry.txt,
which must be UTF-8 text of 1 to 1000 characters.
"""

import os

ENTRY = """THE FRIDGE-RAID POWER SCRAMBLE \u2014 10 minutes, 1 pan, ~26g protein

Ingredients (1 serving):
\u2022 2 large eggs
\u2022 1 slice bread
\u2022 30g grated cheddar
\u2022 60g frozen sweetcorn and peas
\u2022 1 tbsp milk
\u2022 1 tsp butter or oil
\u2022 Salt, black pepper and hot sauce, to taste

Steps:
1. Toast the bread and set it aside. Melt the butter in a pan over medium heat.
2. Tip in the frozen sweetcorn and peas; fry 2 minutes until hot and lightly golden.
3. Whisk the eggs with the milk and a pinch of salt and pepper.
4. Pour the eggs into the pan. Fold slowly with a spatula, scraping the edges, for 2 minutes until just set, soft and creamy — take them off while they still look a little wet.
5. Scatter the cheddar over the top, take the pan off the heat and leave 30 seconds to melt.
6. Pile the scramble onto the toast, add hot sauce, and eat straight away.

Protein: ~26g per serving (eggs 12g + cheddar 7g + bread 4g + milk and veg 3g). Cheap, filling, and faster than the queue at the campus cafe."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(encoded)} bytes, {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
