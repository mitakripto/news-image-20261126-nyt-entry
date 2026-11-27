"""Build entry.png — The World in One Page, 26 November 2026,
in classic broadsheet style.  Run:  python3 main.py
Writes entry.png (1024x1024) next to this file; the build is
deterministic, so re-running reproduces the identical file.
"""

import os

from layout import build

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    img = build()
    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=False)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
