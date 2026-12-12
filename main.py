"""Emit the one-line recipe for this make.fun entry."""

import os
from pathlib import Path

# The whole entry: three cheap things and the move that dresses them up.
# Dry heat first is the point - wet cabbage steams, dry cabbage chars.
RECIPE_LINE = (
    "Miso-butter cabbage steak: cabbage, white miso, butter - sear wedges "
    "dry 4 minutes a side first, then baste; charred edges, steakhouse crust."
)
MAX_CHARS = 160


def check_length(text, cap):
    """Refuse to ship a line the gate would reject."""
    if not 1 <= len(text) <= cap:
        raise ValueError(f"line is {len(text)} chars, cap is {cap}")
    if "\n" in text:
        raise ValueError("entry must stay on a single line")


def main():
    check_length(RECIPE_LINE, MAX_CHARS)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE_LINE, encoding="utf-8")
    print(f"wrote {len(RECIPE_LINE)} characters")


if __name__ == "__main__":
    main()
