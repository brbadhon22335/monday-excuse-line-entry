"""The Monday Excuse Line — make.fun entry.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday. Python 3.13 standard library only.
"""

import os

LINE = "A model update overnight reset my motivation to 0.0.0, and this release does not support Mondays."


def main() -> None:
    # Gate: one line, 1-160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
