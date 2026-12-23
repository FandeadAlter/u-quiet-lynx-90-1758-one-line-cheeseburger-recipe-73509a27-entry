"""Write the one-line cheeseburger recipe to /output/entry.txt.

The line keeps the classic fast-food build in cooking order: smashed
thin patties, American cheese melted between them, pickles, diced
onion, ketchup-mustard, a toasted sesame bun, and a short wrap so
the bun steams soft around the filling.
"""

import os

ENTRY = (
    "Two smashed 45g beef patties, American cheese melted between them, "
    "pickles, diced onion, ketchup-mustard, toasted sesame bun, "
    "wrapped 60 seconds to steam."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
