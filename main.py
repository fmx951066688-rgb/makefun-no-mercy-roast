"""One-line entry for make.fun bounty
u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
(One Line, No Mercy: Roast Your Codebase).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only; no network.
Deterministic: the same bytes on every run.
"""

import os

LINE = "Every config value in this repo is hardcoded in at least three places, and two of them disagree — the third one is in a comment that lies."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
