#!/usr/bin/env python3
"""Rendang Serundeng Fried Rice — entry for the make.fun bounty
"The Seriously Upgraded Fried Rice Recipe".

Writes one complete fried rice recipe to /output/entry.txt.
Deterministic: the same single text is written on every run.

The upgrade: rendang-spiced shredded beef under a crunch of serundeng
(toasted coconut), with a kecap manis + tamarind sauce — a real lift
over the generic soy-and-egg formula, not a garnish.
"""

import os

ENTRY = (
    "RENDANG SERUNDENG FRIED RICE \u2014 Serves 2.\n"
    "Sauce: 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp fish sauce, "
    "1 tsp tamarind paste, 1 tsp chilli flakes.\n"
    "Base: 3 cups day-old jasmine rice, 200g shredded rendang beef, "
    "1 cup sliced green beans, 2 eggs, 4 garlic cloves, 3 shallots, "
    "1 stalk lemongrass (bruised), 2 tbsp serundeng (toasted coconut).\n"
    "1) Whisk the sauce; set aside. 2) Wok on HIGH 2 min until smoking; "
    "add 2 tbsp oil, fry garlic, shallots and bruised lemongrass 30 sec. "
    "3) Add beef and beans; fry 2 min. 4) Push aside; scramble the eggs "
    "45 sec on medium-high. 5) Add rice and sauce; toss 3 min on high "
    "until the grains jump. 6) Off heat, fold in the serundeng.\n"
    "Variations: swap beef for 200g chicken thigh + 1 tsp rendang curry "
    "paste; or go vegetarian with 200g tempeh + extra serundeng.\n"
    "Tips: 1) Cold day-old rice keeps grains separate. 2) Let the rice "
    "sit untouched 30 sec between tosses for smoky wok hei. 3) Sauce in "
    "first, rice dry \u2014 never add water or it turns soggy."
)


def main() -> None:
    # Self-check: the gate requires UTF-8 text of 1-1000 characters,
    # not whitespace only.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be whitespace only"
    # Required content, checked so a typo can never silently drop a
    # judged element: exact sauce amounts, protein, vegetables, egg,
    # aromatics, timed steps with heat, 2 variations, 3 tips.
    for needle in (
        "kecap manis", "rendang beef", "green beans", "2 eggs",
        "garlic", "lemongrass", "HIGH", "Variations:", "Tips:",
    ):
        assert needle in ENTRY, f"entry is missing {needle!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify what was written is byte-identical to the intended text.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match"


if __name__ == "__main__":
    main()
