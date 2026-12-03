#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

The upgrade over plain fried rice: sauce poured around the wok edge so it
caramelises, and a knob of butter at the end for gloss and richness.

Writes one complete fried rice recipe to /output/entry.txt: exact amounts
for sauce, protein, vegetables, egg and aromatics; step-by-step cooking
with times and heat levels; two variations; three tips for separate,
smoky, never-soggy grains. Gate: 1-1000 characters, text only.
"""
import os

ENTRY = """Seriously Upgraded Fried Rice (serves 2)
Rice: 2 cups day-old jasmine rice, cold. Sauce: 1 tbsp soy sauce, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp sesame oil, 1/2 tsp sugar. Protein: 150g diced chicken thigh. Veg: 1/2 cup frozen peas and carrots, 3 spring onions. Egg: 2 eggs. Aromatics: 3 garlic cloves, 1 tsp grated ginger.
1. Mix the sauce; set aside. 2. Wok on high heat, 1 tbsp oil, fry chicken 3 min until golden; remove. 3. Same wok, 1 tbsp oil, scramble eggs 30 sec; remove. 4. Garlic and ginger 20 sec, veg 1 min. 5. Rice in, press flat, fry 2 min undisturbed, toss 2 min. 6. Sauce around the wok edge, chicken and egg back, a knob of butter, toss 1 min on high heat. 7. Spring onions, serve.
Variations: swap chicken for shrimp or lap cheong; add chilli crisp and a fried egg on top.
Tips: use cold day-old rice only; get the wok smoking hot before the oil, that smoke is the wok hei; never crowd the pan or the rice steams and turns soggy."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, outside 1-1000"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
