# SPDX-License-Identifier: MIT
import os

ENTRY = """Smoky Tomato-Bean Skillet, Jammy Eggs (serves 2, 12 min)
Need: 1 tbsp olive oil, 2 garlic cloves sliced, 1 tsp smoked paprika, 1/2 tsp chilli flakes, 400g tin tomatoes, 400g tin white beans drained (240g), 3/4 tsp salt, 1/2 tsp sugar, 1 tsp vinegar, 2 eggs, 2 bread slices.
Ratio: 1 tin tomatoes : 1 tin beans : 2 eggs.
1. Medium heat: oil and garlic 60 seconds, pale gold only; paprika and chilli, 10 seconds.
2. Tomatoes, beans, salt, sugar in. Simmer 5 minutes, mashing 1/3 of the beans in the pan: their starch makes thin tomato juice cling like sauce. Stir in vinegar.
3. Make 2 wells, crack in eggs, lid on, low heat 4 minutes: whites set, yolks runny.
4. Toast bread meanwhile; spoon beans over it, one egg per slice.
Pro tip: Don't stir or add "one more minute" once the eggs land: carryover heat finishes the whites, but a set yolk never runs again, and that liquid gold is the sauce."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
