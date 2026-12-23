#!/usr/bin/env python3
"""Wrapped 60 Seconds to Steam.

A classic fast-food cheeseburger in one line. The recipe is assembled
from ordered parts so each taste cue is easy to audit against the
160-character budget: salted patties smashed for lacy-crisp edges,
American cheese melted between them (not on top, so it stays gooey),
the canonical tangy pickle / minced onion / ketchup-mustard trio, a
toasted sesame bun, and the finishing wrap that steams the whole
sandwich soft and melded, the way a counter burger arrives.
"""

from pathlib import Path
import sys

MAX_CHARS = 160

# Ordered exactly as the burger is built, bottom cue to finishing step.
PARTS = (
    "Two salted beef patties smashed lacy-crisp",
    "American cheese melted between",
    "tangy pickles",
    "minced onion",
    "ketchup-mustard",
    "toasted sesame bun; wrap 60s to steam.",
)


def assemble(parts: tuple[str, ...] = PARTS) -> str:
    """Join the recipe parts into the single entry line."""
    return ", ".join(parts)


def check(line: str) -> str:
    """Enforce the entry contract: one non-empty line, at most 160 chars."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def destinations() -> tuple[Path, Path]:
    """Judge output first, local fallback second."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def write_entry(line: str) -> Path:
    """Write the line (no trailing newline) to the first writable target."""
    last_error: OSError | None = None
    for target in destinations():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:  # e.g. /output not writable outside the judge
            last_error = exc
    raise OSError(f"could not write entry anywhere: {last_error}")


def main() -> int:
    line = check(assemble())
    written_to = write_entry(line)
    print(line)
    print(f"({len(line)} chars, one line -> {written_to})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
