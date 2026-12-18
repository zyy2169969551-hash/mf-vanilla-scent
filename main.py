"""Luxury Vanilla Coffee Room Scent Recipe — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = """Luxury Vanilla-Coffee Simmer Pot
Ingredients: 750ml water; 3 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split (or 2 tsp vanilla extract); 1 cinnamon stick; 2 tbsp brown sugar; 1 strip orange peel; 1 pinch sea salt.
Method: Add everything except vanilla extract to a small saucepan. Bring just to a bare simmer—never a rolling boil—then lower to the gentlest heat for 45-60 minutes, topping up with hot water every 20 minutes so the pan never runs dry. Stir in extract in the last 5 minutes if using it.
Pro tip: keep the lid half-on and a window cracked; the scent should feel like a hotel lobby, not a candle shop. Cool, strain, refrigerate, and re-simmer once within 24 hours; discard after that."""


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
