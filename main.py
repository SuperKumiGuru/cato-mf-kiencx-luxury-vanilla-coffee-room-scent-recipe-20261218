#!/usr/bin/env python3
# Date-and-cardamom espresso-vanilla room scent: simmer Medjool dates with instant espresso, fold in vanilla paste and cardamom, rest overnight in an uncovered dish.

import os

def main():
    os.makedirs("/output", exist_ok=True)

    recipe = (
        "Date\u002dCardamom Espresso\u0026Vanilla Room Warmth\n"
        "\n"
        "Ingredients:\n"
        "  50 g Medjool dates, chopped\n"
        "  1/2 tsp instant espresso powder\n"
        "  2 tsp vanilla bean paste\n"
        "  1/4 tsp ground cardamom\n"
        "  Pinch of sea salt\n"
        "  3 Tbsp filtered water\n"
        "\n"
        "Method:\n"
        "  1. Combine dates, espresso, and water in a saucepan; bring to a simmer over medium.\n"
        "  2. Reduce heat and cook 5 min until dates soften and liquid thickens slightly.\n"
        "  3. Remove from heat; stir in vanilla paste, cardamom, and salt until even.\n"
        "  4. Spread into a wide uncovered ceramic dish; let set undisturbed overnight.\n"
        "\n"
        "Scent: deep roasted date with espresso\u0027s dark bitterness softened by sweet vanilla.\n"
        "Cardamom's floral warmth lifts both, so neither dominates—reminiscent of café à la\n"
        "turque served slow, inviting yet never overpowering any other note in the room."
    )

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
