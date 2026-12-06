"""Blurt-out v2 entry: one line, the excuse a developer blurts out
the instant the production database is gone.

Writes the line to /output/entry.txt (or $OUTPUT_PATH for local checks).
Python stdlib only; deterministic output.
"""

import os

LINE = (
    "Good news: the DELETE finished in 0.4 seconds \u2014 "
    "fastest query we've ever run. "
    "Bad news: it was DELETE FROM users with no WHERE clause."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
