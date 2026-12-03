#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun entry.

Prints the recipe to stdout and writes it to /output/entry.txt,
the artifact the house judge reads. Deterministic: same text every run.
"""

import os

ENTRY = """THE PERFECT ONE-PAN OMELETTE

You need: 3 eggs, 1 tbsp butter, 2 tbsp Gruyère, 1 tbsp chives, 1/4 tsp salt, pinch of pepper.

1. Whisk eggs, salt and pepper for 30 seconds until uniform and frothy, no white streaks.
2. Heat an 8-inch nonstick pan on medium for 1 minute, add the butter and swirl until foaming, about 20 seconds — never let it brown.
3. Pour in the eggs, stir gently 20 seconds, then leave alone 30 seconds until the edges set.
4. Scatter cheese and chives over one half, fold it over, slide onto a warm plate.

VARIATIONS
• Mushroom & thyme: sauté 3 mushrooms in the butter 2 minutes before the eggs go in.
• Smoked salmon: swap the cheese for 2 tbsp crème fraîche, lay 30 g smoked salmon on top after folding.

TIPS
1. Pull the pan off the heat while the top still looks wet — carryover heat finishes it without turning rubbery.
2. Medium heat only: high heat browns the outside before the inside sets.
3. Warm the plate first; a cold plate steals the fluff in seconds."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
