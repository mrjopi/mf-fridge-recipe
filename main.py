#!/usr/bin/env python3
"""Morning Crisp — Fridge Raid Breakfast entry.

Writes one complete 10-minute, high-protein student breakfast recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Recipe: THE GOLDEN PAN SMASH — crispy oat-egg skillet with molten cheese.
1 serving, 10 minutes, 1 pan, ~34 g protein.
"""

import os

ENTRY = """THE GOLDEN PAN SMASH — crispy oat-egg skillet with molten cheese
1 serving · 10 min · 1 pan · ~34 g protein

Ingredients:
- 2 eggs (12 g)
- 40 g oats (5 g)
- 30 g cheddar, grated (7 g)
- 100 g Greek yogurt, to dollop (10 g)
- 1 handful frozen spinach, thawed, squeezed dry
- 1 tsp butter or oil, 1 pinch chilli flakes, salt and pepper

Steps:
1. Beat the eggs in a mug with the oats, salt and pepper; rest 1 minute so the oats soak it up.
2. Melt the butter in a pan on medium heat until foaming. Add the spinach and chilli flakes; fry 30 seconds until sizzling.
3. Pour in the mix and swirl into a thin round. Cook 2 minutes until the edges set and the base turns golden and crisp.
4. Scatter the cheddar over one half, fold in half and press gently; cook 1 minute more until the cheese melts and pulls.
5. Slide onto a plate, spoon the yogurt on top and add a last pinch of chilli flakes. Eat while the cheese stretches.

Protein per serving: ~34 g (eggs 12 + oats 5 + cheddar 7 + yogurt 10)."""

MAX_CHARS = 1000


def self_check(path):
    """Gate: entry must be non-empty UTF-8 text within the 1-1000 char limit,
    and what was written must match ENTRY exactly."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "entry length outside 1-1000 chars"
    assert written.strip(), "entry is only whitespace"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    self_check(path)


if __name__ == "__main__":
    main()
