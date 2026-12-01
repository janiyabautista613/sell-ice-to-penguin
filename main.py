"""Sell Ice to a Penguin in One Line.

Writes a single one-line sales pitch (at most 199 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR).

The pitch sidesteps the tired snow, cold and fish jokes and sells the
ice as prime real estate instead: a penguin already has ice, so the
sale has to be about the upgrade.
"""

import os

LINE = (
    "This isn't just ice, sir \u2014 it's a penthouse: ocean views, "
    "a private slide, and not one neighbour waddling through "
    "your yard at 6 a.m. \u2014 yours for a song."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
