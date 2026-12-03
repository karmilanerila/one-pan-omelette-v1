"""One Pan, One Perfect Omelette — V1.

Writes one complete omelette recipe to /output/entry.txt.
Mechanism: butter-foam + 30-second lid-steam finish — the trapped steam
finishes the top, so the omelette is never flipped and never goes rubbery.
Stdlib only. Respects MAKEFUN_OUTPUT_DIR. Writes directly with open("wb")
+ chmod 0644; no tempfile, no deletion of /output.
"""

import os

RECIPE = (
    "THE 90-SECOND BUTTER-FOAM OMELETTE\n"
    "\n"
    "3 large eggs (150g), 1 tbsp cold water, 1/4 tsp salt, 20g salted butter, "
    "30g Gruyere, 2 tbsp chives, pepper.\n"
    "\n"
    "1. Whisk eggs, water and salt 20 seconds, then strain through a sieve — "
    "just silk, no stringy bits.\n"
    "2. Melt butter in a 20cm pan over medium heat, 60 seconds, until it foams "
    "and smells like hazelnuts.\n"
    "3. Pour in eggs, stir slowly 20 seconds, then stop; let the bottom set "
    "30 seconds.\n"
    "4. Scatter Gruyere and chives, lid on, heat OFF, 30 seconds: trapped "
    "steam finishes the top — no flip, never rubbery.\n"
    "5. Slide onto a plate, fold, pepper — edges golden, middle trembles.\n"
    "\n"
    "VARIATIONS: 1) Smoky — 30g Manchego + 2 tbsp diced chorizo instead of "
    "Gruyere. 2) Green — 30g wilted spinach + 20g feta + lemon zest instead "
    "of chives.\n"
    "\n"
    "TIPS: 1) Cold water, not milk — milk toughens; water steams "
    "eggs fluffy. 2) Pull off heat while the middle looks wet — it "
    "sets on the plate. 3) Salt before whisking, never after — salted late, "
    "the curd weeps."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    assert 1 <= len(data) <= 1000, f"entry length {len(data)} out of gate 1-1000"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
