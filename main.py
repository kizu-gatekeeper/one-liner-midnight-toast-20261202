"""Write one midnight toast recipe: one slice, four pantry ingredients.

The recipe: whipped honey-chilli peanut butter on dark-toasted sourdough.
Whipping the peanut butter with honey and chilli flakes makes it pale and
cloud-soft, the hot toast crackles under it, and a finish of flaky salt
and one last thread of honey gives sweet, heat, salt and crunch in a
single bite. Four ordinary pantry staples, no special equipment, five
minutes, written so a first-time cook cannot get it wrong.
"""

import os

RECIPE = (
    "Midnight Whipped Honey-Chilli Peanut Butter Toast: toast one thick "
    "slice of sourdough dark and shattering. While it crisps, whip 2 tbsp "
    "peanut butter with 1 tsp honey and a pinch of chilli flakes until "
    "pale and cloud-soft. Pile it high onto the hot toast in swoops, drizzle "
    "over one more thread of honey, and finish with flaky salt and a "
    "final whisper of chilli. Eat it standing at the counter: crackle, "
    "cream, warmth, sweet \u2014 in that order."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
