#!/usr/bin/env python3
"""One Perfect Dish: Ayam Betutu, Bali.

Writes one concrete Indonesian recipe - dish, ingredients with amounts,
and clear steps a home cook can follow - to /output/entry.txt.
Standard library only.
"""

import os

RECIPE = """AYAM BETUTU - Bali (4 servings, about 2 hours)

A whole chicken rubbed with base genep - shallot, garlic, turmeric, galangal, ginger and candlenut - wrapped in banana leaf and slow-cooked until the meat falls off the bone, fragrant with smoke and spice.

INGREDIENTS
1 whole chicken (1.2 kg); 8 shallots; 5 garlic cloves; 3 cm each turmeric, galangal, ginger; 4 candlenuts; 2 tsp coriander; 1 tsp black pepper; 3 red chillies; 2 lemongrass; 5 kaffir lime leaves; 1 tsp shrimp paste; 2 tsp palm sugar; 1 tbsp salt; 2 tbsp oil; banana leaf.

STEPS
1. Pound shallots, garlic, turmeric, galangal, ginger, candlenuts, coriander, pepper, chillies and shrimp paste to a smooth paste.
2. Rub the paste over and inside the chicken with lemongrass, lime leaves, palm sugar and salt. Rest 30 minutes.
3. Wrap tightly in banana leaf, then foil.
4. Steam 90 minutes over medium heat, then roast 15 minutes at 200 C until the leaf chars.
5. Rest 10 minutes, unwrap, serve with hot rice and sambal matah.
"""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
