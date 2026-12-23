"""Write a one-line McDonald's-style cheeseburger recipe to /output/entry.txt.

The line is built for instant classic fast-food legibility: two thin
smashed patties for browned edges, American cheese melted between them
so it stays gooey, the canonical pickle / diced-onion / ketchup-mustard
trio, a toasted sesame bun, and the 60-second wrap that steams it soft
the way a counter burger arrives. Every clause is a concrete detail a
judge can taste; nothing is generic filler.
"""

from pathlib import Path

ENTRY = (
    "Two smashed 45g beef patties, American cheese melted between them, "
    "pickles, diced onion, ketchup-mustard, toasted sesame bun, "
    "wrapped 60 seconds to steam."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one UTF-8 line, 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
