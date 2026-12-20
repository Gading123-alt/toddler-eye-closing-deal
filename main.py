"""Toddler's One-Line Negotiation entry.

Writes the single negotiated line to entry.txt in the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

LINE = (
    "Deal, Mama: one story, one eye shut; two stories, both eyes "
    "shut tight; no story, I stare at you all night."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
